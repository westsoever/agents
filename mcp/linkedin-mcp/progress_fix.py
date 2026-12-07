"""Cursor MCP client compatibility for upstream progress notifications."""

from __future__ import annotations

from typing import Any

from fastmcp import Context


def apply_cursor_progress_compat() -> None:
    """Skip terminal 'Complete' progress — Cursor clears the token before it arrives."""
    original = Context.report_progress

    async def safe_report_progress(
        self: Context,
        progress: float,
        total: float | None = None,
        message: str | None = None,
    ) -> None:
        if progress == 100 and total == 100 and message == "Complete":
            return
        await original(self, progress, total=total, message=message)

    Context.report_progress = safe_report_progress  # type: ignore[method-assign]

    from linkedin_mcp_server import callbacks

    async def safe_on_complete(
        self: callbacks.MCPContextProgressCallback,
        scraper_type: str,
        result: Any,
    ) -> None:
        return

    callbacks.MCPContextProgressCallback.on_complete = safe_on_complete  # type: ignore[method-assign]
