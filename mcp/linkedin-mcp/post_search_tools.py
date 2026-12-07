"""Composite MCP tool: search_posts_and_articles (stickerdaniel extractor + keyword filter)."""

from __future__ import annotations

import logging
from typing import Annotated, Any, Literal

from fastmcp import Context, FastMCP
from pydantic import Field

from linkedin_mcp_server.config.schema import DEFAULT_TOOL_TIMEOUT_SECONDS
from linkedin_mcp_server.core.exceptions import AuthenticationError
from linkedin_mcp_server.dependencies import get_ready_extractor, handle_auth_error
from linkedin_mcp_server.error_handler import raise_tool_error
from linkedin_mcp_server.scraping import parse_person_sections
from linkedin_mcp_server.scraping.extractor import _RATE_LIMITED_MSG

from post_search import trim_linkedin_scrape_result

logger = logging.getLogger(__name__)

SourceType = Literal["company", "person", "feed"]


class _ProgressCallback:
    """Report scrape progress without a terminal Complete notification."""

    def __init__(self, ctx: Context) -> None:
        self.ctx = ctx

    async def on_start(self, scraper_type: str, url: str) -> None:
        await self.ctx.report_progress(
            progress=0, total=100, message=f"Starting {scraper_type}"
        )

    async def on_progress(self, message: str, percent: int) -> None:
        await self.ctx.report_progress(progress=percent, total=100, message=message)

    async def on_complete(self, scraper_type: str, result: Any) -> None:
        return

    async def on_error(self, error: Exception) -> None:
        await self.ctx.report_progress(
            progress=0, total=100, message=f"Error: {error}"
        )


def register_post_search_tools(
    mcp: FastMCP, *, tool_timeout: float = DEFAULT_TOOL_TIMEOUT_SECONDS
) -> None:
    @mcp.tool(
        timeout=tool_timeout,
        title="Search Posts and Articles",
        annotations={"readOnlyHint": True, "openWorldHint": True},
        tags={"posts", "search", "articles"},
    )
    async def search_posts_and_articles(
        query: str,
        source: SourceType,
        ctx: Context,
        company_name: str | None = None,
        linkedin_username: str | None = None,
        num_posts: Annotated[int, Field(ge=1, le=50)] = 10,
        max_results: Annotated[int, Field(ge=1, le=20)] = 5,
    ) -> dict[str, Any]:
        """
        Fetch LinkedIn posts/articles and return keyword-filtered, token-efficient snippets.

        Wraps stickerdaniel/linkedin-mcp-server post sources:
        - company: recent posts from a company feed (company_name = URL slug, e.g. "allianz")
        - person: activity/posts section on a member profile (linkedin_username)
        - feed: authenticated user's home feed

        Args:
            query: Keywords to filter post/article text (e.g. "private equity pension fund")
            source: Where to fetch posts from
            company_name: Required when source=company
            linkedin_username: Required when source=person
            num_posts: Feed scroll target when source=feed (1-50)
            max_results: Max matching snippets to return after filtering

        Returns:
            Compact dict: source_url, query, match_count, matches[{text, matched_terms, urls}], reference_urls
        """
        try:
            extractor = await get_ready_extractor(
                ctx, tool_name="search_posts_and_articles"
            )

            if source == "company":
                if not company_name:
                    raise ValueError("company_name is required when source=company")
                await ctx.report_progress(0, 100, f"Fetching posts for company {company_name}")
                url = f"https://www.linkedin.com/company/{company_name}/posts/"
                extracted = await extractor.extract_page(url, section_name="posts")
                raw = _page_result(url, extracted)
            elif source == "person":
                if not linkedin_username:
                    raise ValueError(
                        "linkedin_username is required when source=person"
                    )
                await ctx.report_progress(0, 100, f"Fetching posts for {linkedin_username}")
                requested, _unknown = parse_person_sections("posts")
                cb = _ProgressCallback(ctx)
                raw = await extractor.scrape_person(
                    linkedin_username, requested, callbacks=cb
                )
            else:
                await ctx.report_progress(0, 100, "Fetching home feed")
                extracted = await extractor.extract_feed(num_posts=num_posts)
                url = "https://www.linkedin.com/feed/"
                raw = _page_result(url, extracted, section_key="feed")

            return trim_linkedin_scrape_result(
                raw, query, max_results=max_results
            )

        except AuthenticationError as e:
            try:
                await handle_auth_error(e, ctx)
            except Exception as relogin_exc:
                raise_tool_error(relogin_exc, "search_posts_and_articles")
        except Exception as e:
            raise_tool_error(e, "search_posts_and_articles")


def _page_result(url: str, extracted: Any, *, section_key: str = "posts") -> dict[str, Any]:
    sections: dict[str, str] = {}
    references: dict[str, list[Any]] = {}
    section_errors: dict[str, Any] = {}
    if extracted.text and extracted.text != _RATE_LIMITED_MSG:
        sections[section_key] = extracted.text
        if extracted.references:
            references[section_key] = extracted.references
    elif extracted.error:
        section_errors[section_key] = extracted.error

    result: dict[str, Any] = {"url": url, "sections": sections}
    if references:
        result["references"] = references
    if section_errors:
        result["section_errors"] = section_errors
    return result
