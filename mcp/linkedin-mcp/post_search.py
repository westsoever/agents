"""Token-efficient parsing and keyword filtering for LinkedIn post/article text."""

from __future__ import annotations

import re
from typing import Any

DEFAULT_SNIPPET_LEN = 280
DEFAULT_MAX_RESULTS = 5
ARTICLE_URL_PATTERN = re.compile(
    r"https?://(?:www\.)?linkedin\.com/pulse/[^\s)>\]]+|/pulse/[^\s)>\]]+",
    re.IGNORECASE,
)
POST_URL_PATTERN = re.compile(
    r"https?://(?:www\.)?linkedin\.com/(?:feed/update|posts)/[^\s)>\]]+|"
    r"/(?:feed/update|posts)/[^\s)>\]]+",
    re.IGNORECASE,
)


def _query_terms(query: str) -> list[str]:
    return [t.lower() for t in re.split(r"\s+", query.strip()) if len(t) > 2]


def _split_paragraphs(text: str) -> list[str]:
    chunks = [p.strip() for p in re.split(r"\n{2,}", text) if p.strip()]
    if len(chunks) <= 1 and len(text) > 400:
        chunks = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return chunks


def _snippet(text: str, max_len: int = DEFAULT_SNIPPET_LEN) -> str:
    cleaned = re.sub(r"\s+", " ", text).strip()
    if len(cleaned) <= max_len:
        return cleaned
    return cleaned[: max_len - 1].rstrip() + "…"


def _extract_urls(text: str) -> dict[str, list[str]]:
    articles = list(dict.fromkeys(ARTICLE_URL_PATTERN.findall(text)))
    posts = list(dict.fromkeys(POST_URL_PATTERN.findall(text)))
    return {"articles": articles[:10], "posts": posts[:10]}


def filter_posts_by_query(
    text: str,
    query: str,
    *,
    max_results: int = DEFAULT_MAX_RESULTS,
    snippet_len: int = DEFAULT_SNIPPET_LEN,
) -> list[dict[str, Any]]:
    """Return post/article snippets from raw LinkedIn section text matching query terms."""
    if not text or not text.strip():
        return []

    terms = _query_terms(query)
    paragraphs = _split_paragraphs(text)
    results: list[dict[str, Any]] = []

    for paragraph in paragraphs:
        lower = paragraph.lower()
        matched = [t for t in terms if t in lower] if terms else []
        if terms and not matched:
            continue

        urls = _extract_urls(paragraph)
        entry: dict[str, Any] = {
            "text": _snippet(paragraph, snippet_len),
            "matched_terms": matched,
        }
        if urls["articles"]:
            entry["article_urls"] = urls["articles"]
        if urls["posts"]:
            entry["post_urls"] = urls["posts"]
        results.append(entry)
        if len(results) >= max_results:
            break

    if not results and text.strip():
        urls = _extract_urls(text)
        results.append(
            {
                "text": _snippet(text, snippet_len),
                "matched_terms": [],
                "note": "No keyword match; returning summary snippet",
                **({k: v for k, v in urls.items() if v}),
            }
        )
    return results


def trim_linkedin_scrape_result(
    raw: dict[str, Any],
    query: str,
    *,
    max_results: int = DEFAULT_MAX_RESULTS,
    snippet_len: int = DEFAULT_SNIPPET_LEN,
) -> dict[str, Any]:
    """Turn stickerdaniel-style scrape dict into a compact search result."""
    sections = raw.get("sections") or {}
    combined_text = "\n\n".join(str(v) for v in sections.values() if v)
    matches = filter_posts_by_query(
        combined_text, query, max_results=max_results, snippet_len=snippet_len
    )

    refs = raw.get("references") or {}
    ref_urls: list[str] = []
    for ref_list in refs.values():
        if not isinstance(ref_list, list):
            continue
        for ref in ref_list:
            if isinstance(ref, dict) and ref.get("url"):
                ref_urls.append(str(ref["url"]))
            elif isinstance(ref, str):
                ref_urls.append(ref)

    if query and ref_urls:
        terms = _query_terms(query)
        if terms:
            ref_urls = [
                u
                for u in ref_urls
                if any(t in u.lower() for t in terms) or not terms
            ][:max_results]

    out: dict[str, Any] = {
        "source_url": raw.get("url", ""),
        "query": query,
        "match_count": len(matches),
        "matches": matches,
    }
    if ref_urls:
        out["reference_urls"] = ref_urls[:max_results]
    if raw.get("section_errors"):
        out["section_errors"] = raw["section_errors"]
    return out
