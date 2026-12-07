"""Batch MCP tool: find_profiles (people search for a list of names, compact ranked matches)."""

from __future__ import annotations

import asyncio
import logging
import random
import time
from typing import Annotated, Any
from urllib.parse import quote_plus

from fastmcp import Context, FastMCP
from pydantic import BaseModel, Field

from linkedin_mcp_server.dependencies import get_or_create_browser, get_ready_extractor
from linkedin_mcp_server.error_handler import raise_tool_error
from linkedin_mcp_server.hidden_target import open_hidden_page
from linkedin_mcp_server.scraping.extractor import _RATE_LIMITED_MSG, LinkedInExtractor

from people_match import parse_cards, rank

logger = logging.getLogger(__name__)

# Whole-batch wall-clock budget; partial results come back before the tool timeout.
_BUDGET_SECONDS = 540.0
_TOOL_TIMEOUT_SECONDS = 600.0


class Person(BaseModel):
    name: str
    org_hint: str = ""


class _KeepPage:
    """open_hidden_page closes its 'startup' page; we want to keep the main one."""

    async def close(self) -> None:
        return


def register_find_profiles_tool(mcp: FastMCP) -> None:
    @mcp.tool(
        timeout=_TOOL_TIMEOUT_SECONDS,
        title="Find Profiles",
        annotations={"readOnlyHint": True, "openWorldHint": True},
        tags={"person", "search", "batch"},
    )
    async def find_profiles(
        people: Annotated[list[Person], Field(min_length=1, max_length=100)],
        ctx: Context,
        location: str | None = "Denmark",
        concurrency: Annotated[int, Field(ge=1, le=3)] = 1,
        min_interval: Annotated[float, Field(ge=1.0, le=30.0)] = 2.0,
    ) -> dict[str, Any]:
        """
        Find LinkedIn profile URLs for a list of people in one call.

        One people search per name (keywords = name, plus the location filter). Cards whose
        name matches are ranked by how many org_hint words they contain. Returns the top 3
        candidates per person with a status: confirmed, name_only, ambiguous or none.

        Safety: at most `concurrency` hidden tabs, and searches start at least
        `min_interval` seconds apart across all tabs (plus jitter). The batch stops at the
        first auth challenge, rate limit, soft rate limit or other error and returns what it
        has, the reason, and `not_searched` (names to resume with later). It never retries.

        Args:
            people: [{name, org_hint}] - org_hint is free text such as "CTO, Acme Robotics"
            location: LinkedIn location filter text (None to search worldwide)
            concurrency: Parallel hidden tabs (1-3). Default 1: the first 3-tab test run
                ended in a forced logout (cause unproven), so raise it only knowingly.
            min_interval: Minimum seconds between search starts across all tabs (>= 1)
        """
        try:
            extractor = await get_ready_extractor(ctx, tool_name="find_profiles")
            browser = await get_or_create_browser()
        except Exception as e:
            raise_tool_error(e, "find_profiles")

        queue = list(enumerate(people))
        results: dict[int, dict[str, Any]] = {}
        stop: dict[str, Any] = {}
        gate = asyncio.Lock()
        last_start = [0.0]
        t0 = time.monotonic()

        async def paced() -> bool:
            """Wait for this search's slot; False when the batch must stop."""
            async with gate:
                if stop:
                    return False
                if time.monotonic() - t0 > _BUDGET_SECONDS:
                    stop.setdefault("reason", "time_budget")
                    return False
                wait = last_start[0] + min_interval + random.uniform(0, 0.5) - time.monotonic()
                if wait > 0:
                    await asyncio.sleep(wait)
                last_start[0] = time.monotonic()
                return not stop

        async def worker(ex: LinkedInExtractor) -> None:
            while queue and await paced():
                if not queue:
                    return
                i, p = queue.pop(0)
                params = f"keywords={quote_plus(p.name)}"
                if location:
                    params += f"&location={quote_plus(location)}"
                url = f"https://www.linkedin.com/search/results/people/?{params}"
                try:
                    # _extract_page_once: upstream extract_page retries soft limits after 5 s
                    # and hides errors as empty text; we want to stop instead.
                    page = await ex._extract_page_once(url, "search_results", max_scrolls=0)
                except Exception as e:  # auth challenge, RateLimitError, network...
                    queue.insert(0, (i, p))
                    stop.setdefault("reason", f"{type(e).__name__}: {e}"[:300])
                    stop.setdefault("at", p.name)
                    return
                if page.text == _RATE_LIMITED_MSG:
                    queue.insert(0, (i, p))
                    stop.setdefault("reason", "soft_rate_limit")
                    stop.setdefault("at", p.name)
                    return
                raw = {
                    "sections": {"search_results": page.text},
                    "references": {"search_results": page.references},
                }
                results[i] = rank(p.name, p.org_hint, parse_cards(raw))
                await ctx.report_progress(len(results), len(people), p.name)

        extra = []
        try:
            for _ in range(min(concurrency, len(people)) - 1):
                extra.append(await open_hidden_page(browser.context, _KeepPage()))
            await asyncio.gather(
                worker(extractor), *(worker(LinkedInExtractor(pg)) for pg in extra)
            )
        finally:
            for pg in extra:
                try:
                    await pg.close()
                except Exception:
                    logger.debug("Could not close extra tab", exc_info=True)

        out: dict[str, Any] = {
            "results": [results[i] for i in sorted(results)],
            "searched": len(results),
            "seconds": round(time.monotonic() - t0, 1),
        }
        if stop:
            out["stopped"] = stop
            out["not_searched"] = [p.model_dump() for _, p in sorted(queue)]
        return out
