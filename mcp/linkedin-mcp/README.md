# linkedin-mcp

Browser-session MCP server for LinkedIn research. Wraps
[stickerdaniel/linkedin-mcp-server](https://github.com/stickerdaniel/linkedin-mcp-server)
(PyPI `mcp-server-linkedin`) and adds `search_posts_and_articles`, which returns
keyword-filtered snippets instead of raw page dumps.

Tools: `get_my_profile`, `get_person_profile`, `search_people`, `search_companies`,
`get_company_employees`, `search_posts_and_articles`, `get_inbox`, `get_conversation`, `send_message`.

> It drives your own logged-in LinkedIn session through a browser, not the official API.
> LinkedIn's User Agreement restricts automated access. Use sparingly.

## Pinned to upstream 4.24.0

`post_search_tools.py` imports `_RATE_LIMITED_MSG` from `linkedin_mcp_server.scraping.extractor`, which
upstream dropped in 4.24.1 (and the whole `scraping` package in 4.26.0). 4.24.0 is the last release with it. To move to a newer upstream, port the imports first
(`parse_person_sections`, `_RATE_LIMITED_MSG`, `extract_page`, `scrape_person`, `extract_feed`).

## Setup

1. Register globally (`install.sh` in the repo root does this for you):
   `claude mcp add --scope user linkedin -- uvx --with mcp-server-linkedin==4.24.0 python <repo>/mcp/linkedin-mcp/server.py`
2. Log in once (interactive, opens a browser, session kept in `~/.linkedin-mcp/`):
   `uvx mcp-server-linkedin@4.24.0 --login`
3. Restart Claude Code and call `get_my_profile`.

## Tests

`python -m pytest test_post_search.py` (only covers the pure filtering code, no browser).
