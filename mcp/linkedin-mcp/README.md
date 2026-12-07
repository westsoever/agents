# linkedin-mcp

Browser-session MCP server for LinkedIn research. Wraps
[stickerdaniel/linkedin-mcp-server](https://github.com/stickerdaniel/linkedin-mcp-server)
(PyPI `mcp-server-linkedin`) and adds `search_posts_and_articles`, which returns
keyword-filtered snippets instead of raw page dumps.

Tools: `get_my_profile`, `get_person_profile`, `search_people`, `search_companies`,
`get_company_employees`, `search_posts_and_articles`, `find_profiles`, `get_inbox`, `get_conversation`, `send_message`.

> It drives your own logged-in LinkedIn session through a browser, not the official API.
> LinkedIn's User Agreement restricts automated access. Use sparingly.

## find_profiles (batch name -> profile URL)

`find_profiles(people=[{name, org_hint}], location="Denmark", concurrency=1, min_interval=2.0)`
runs one people search per name and returns the top 3 name-matching cards per person, ranked by
how many `org_hint` words they contain, with a status (`confirmed`, `name_only`, `ambiguous`,
`none`). About 0.5 KB per person instead of ~4 KB of raw page text per `search_people` call.

- Searches start at least `min_interval` s apart (plus jitter) across all tabs; `concurrency`
  (max 3) opens extra hidden tabs. Default is 1 tab.
- It stops at the first auth challenge, rate limit or soft rate limit and never retries:
  the result then has `stopped` and `not_searched` (pass those to resume later).
- Measured (Dec 2026): one search page costs ~6-7 s in the browser (goto 2.5-4.7 s, render
  waits ~2 s). One tab: 5 names in 31 s (6.2 s/name). Three tabs: 9 names in 49 s (5.5 s/name,
  no real gain), then LinkedIn logged the session out (cause unproven).
- One call stops after a 540 s budget (`stopped.reason = time_budget`), about 75 names at the
  defaults. For 100 names, call again with `not_searched`.
- Logic is in `people_match.py` (pure, tested in `test_people_match.py`).

`server.py` sets `LINKEDIN_TRACE_MODE=off` unless you set it yourself: no per-navigation
screenshots under `~/.linkedin-mcp/trace-runs/`, and also no on-error traces. Set
`LINKEDIN_TRACE_MODE=on_error` when debugging.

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

`python -m pytest test_post_search.py test_people_match.py` (pure code only, no browser).
