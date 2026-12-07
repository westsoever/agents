#!/usr/bin/env python3
"""
LinkedIn MCP: stickerdaniel/linkedin-mcp-server tools plus search_posts_and_articles.

Launch (see register command in README.md):
  uvx --with mcp-server-linkedin==4.24.0 python server.py
First-time login: uvx mcp-server-linkedin@4.24.0 --login
"""

from __future__ import annotations

import sys
from pathlib import Path

# Ensure local post_search modules resolve when launched via uvx --with
sys.path.insert(0, str(Path(__file__).resolve().parent))

try:
    from linkedin_mcp_server.server import create_mcp_server
except ImportError as exc:
    raise SystemExit(
        "linkedin_mcp_server not found. Launch via:\n"
        "  uvx --with mcp-server-linkedin==4.24.0 python server.py"
    ) from exc

from post_search_tools import register_post_search_tools
from progress_fix import apply_cursor_progress_compat


def main() -> None:
    apply_cursor_progress_compat()
    mcp = create_mcp_server()
    register_post_search_tools(mcp)
    mcp.run(transport="stdio", show_banner=False)


if __name__ == "__main__":
    main()
