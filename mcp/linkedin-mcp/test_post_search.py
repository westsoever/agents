"""Unit tests for post_search (no browser / no linkedin_mcp_server import)."""

from post_search import filter_posts_by_query, trim_linkedin_scrape_result


def test_filter_posts_by_query_matches_keywords():
    text = (
        "Allianz announces new private equity allocation.\n\n"
        "Team building event photos from Munich office.\n\n"
        "Pension fund invests in growth equity mandate for 2026."
    )
    matches = filter_posts_by_query(text, "pension equity", max_results=5)
    assert len(matches) >= 2
    assert any("pension" in m["text"].lower() for m in matches)
    assert matches[0]["matched_terms"]


def test_filter_posts_detects_pulse_urls():
    text = "Read our report https://www.linkedin.com/pulse/pe-outlook-2026-allianz"
    matches = filter_posts_by_query(text, "outlook", max_results=1)
    assert matches[0].get("article_urls")


def test_trim_linkedin_scrape_result():
    raw = {
        "url": "https://www.linkedin.com/company/allianz/posts/",
        "sections": {"posts": "Launching alternatives fund. CIO discusses PE allocations."},
        "references": {"posts": [{"kind": "feed_post", "url": "/posts/abc123"}]},
    }
    out = trim_linkedin_scrape_result(raw, "alternatives CIO", max_results=3)
    assert out["match_count"] >= 1
    assert out["source_url"].startswith("https://")
    assert "matches" in out
