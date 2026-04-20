"""
confluence_read.py

Read a specific Confluence page by space key and title via the Atlassian MCP server.

Which MCP tools are used:
  1. search_confluence_pages – find the page ID from space + title using CQL.
  2. get_confluence_page      – retrieve the full page content by ID.

Usage:
  python confluence_read.py <spaceKey> "<page title>"

Examples:
  python confluence_read.py MYSPACE "Getting Started"
  python confluence_read.py ~personal "My Notes"
"""

import asyncio
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from mcp_client import create_atlassian_client


# ---------------------------------------------------------------------------
# CLI argument validation
# ---------------------------------------------------------------------------

if len(sys.argv) < 3:
    print(
        'Usage: python confluence_read.py <spaceKey> "<page title>"',
        file=sys.stderr,
    )
    sys.exit(1)

_space_key = sys.argv[1]
_page_title = sys.argv[2]


# ---------------------------------------------------------------------------
# Core logic
# ---------------------------------------------------------------------------

async def main() -> int:
    async with create_atlassian_client() as session:
        print(f'Reading Confluence page: "{_page_title}" in space {_space_key}\n')

        # ── Step 1: find the page ID via CQL search ─────────────────────────
        cql = f'space = "{_space_key}" AND title = "{_page_title}"'
        try:
            search_result = await session.call_tool(
                "search_confluence_pages",
                {"cql": cql, "limit": 1},
            )
        except Exception as exc:
            print(f"Error searching for page: {exc}", file=sys.stderr)
            return 1

        if search_result.isError:
            error_text = search_result.content[0].text if search_result.content else "(no details)"
            print(f"Error searching for page: {error_text}", file=sys.stderr)
            return 1

        if not search_result.content:
            print(
                f'Page not found: "{_page_title}" in space "{_space_key}"',
                file=sys.stderr,
            )
            return 1

        try:
            raw_search = json.loads(search_result.content[0].text)
            results: list[dict] = (
                raw_search.get("results", raw_search)
                if isinstance(raw_search, dict)
                else raw_search
            )
            page_id: str | None = results[0].get("id") if results else None
        except (json.JSONDecodeError, IndexError, AttributeError):
            # If JSON parsing fails, print whatever the tool returned as-is
            print(search_result.content[0].text)
            return 0

        if not page_id:
            print(
                f'Page not found: "{_page_title}" in space "{_space_key}"',
                file=sys.stderr,
            )
            return 1

        # ── Step 2: fetch full page content by ID ────────────────────────────
        # mcp-atlassian exposes get_confluence_page (or get_page) for this.
        try:
            page_result = await session.call_tool(
                "get_confluence_page",
                {"page_id": page_id},
            )
        except Exception as exc:
            print(f"Error retrieving page content: {exc}", file=sys.stderr)
            return 1

        if page_result.isError:
            error_text = page_result.content[0].text if page_result.content else "(no details)"
            print(f"Error retrieving page content: {error_text}", file=sys.stderr)
            return 1

        if not page_result.content:
            print("(empty response from get_confluence_page)")
            return 0

        try:
            raw_page = json.loads(page_result.content[0].text)
        except (json.JSONDecodeError, AttributeError):
            # Print the raw text if not JSON (some tool versions return markdown)
            print(page_result.content[0].text[:500])
            return 0

        if isinstance(raw_page, str):
            # Some mcp-atlassian versions return the body as a plain string inside JSON
            print(raw_page[:500])
            return 0

        title = raw_page.get("title", _page_title)
        # Version / last-modified
        last_modified = (
            raw_page.get("version", {}).get("when")
            or raw_page.get("history", {}).get("lastUpdated", {}).get("when")
            or "unknown"
        )
        # Body lives in different locations depending on expansion level
        body_value: str = (
            raw_page.get("body", {}).get("storage", {}).get("value")
            or raw_page.get("body", {}).get("view", {}).get("value")
            or raw_page.get("content")
            or "(no body content)"
        )

        print(f"Title:         {title}")
        print(f"Last modified: {last_modified}")
        print(f"Page ID:       {page_id}")
        print()
        print("Body (first 500 chars):")
        print("─" * 40)
        print(body_value[:500])

    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
