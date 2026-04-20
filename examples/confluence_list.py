"""
confluence_list.py

List pages in a Confluence space via the Atlassian MCP server.

Which MCP tool is used:
  search_confluence_pages – accepts a CQL query string and a limit, returns a
  JSON payload with a "results" array of Confluence page objects.

Usage:
  python confluence_list.py [spaceKey]

Examples:
  python confluence_list.py
  python confluence_list.py MYSPACE
"""

import asyncio
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from mcp_client import create_atlassian_client


# ---------------------------------------------------------------------------
# CLI argument parsing
# ---------------------------------------------------------------------------

_space_key = (
    sys.argv[1]
    if len(sys.argv) > 1
    else os.environ.get("CONFLUENCE_SPACE_KEY", "~personal")
)


# ---------------------------------------------------------------------------
# Core logic
# ---------------------------------------------------------------------------

async def main() -> None:
    async with create_atlassian_client() as session:
        print(f"Listing pages in Confluence space: {_space_key}\n")

        # CQL (Confluence Query Language) mirrors Jira's JQL.
        # We order by lastmodified so the most recently edited pages appear first.
        cql = f'space = "{_space_key}" ORDER BY lastmodified DESC'

        try:
            result = await session.call_tool(
                "search_confluence_pages",
                {"cql": cql, "limit": 20},
            )
        except Exception as exc:
            print(f"Error calling search_confluence_pages: {exc}", file=sys.stderr)
            sys.exit(1)

        if not result.content:
            print("No pages returned.")
            return

        try:
            raw = json.loads(result.content[0].text)
            pages: list[dict] = raw.get("results", raw) if isinstance(raw, dict) else raw
        except (json.JSONDecodeError, AttributeError):
            print(result.content[0].text)
            return

        if not pages:
            print(f'No pages found in space "{_space_key}".')
            return

        print(f"Found {len(pages)} page(s):\n")
        for page in pages:
            page_id = page.get("id", "?")
            title = page.get("title", "(no title)")
            # Last-modified timestamp may live in different fields depending on
            # the Confluence API version / expansion level returned by mcp-atlassian.
            last_modified = (
                page.get("version", {}).get("when")
                or page.get("history", {}).get("lastUpdated", {}).get("when")
                or "unknown"
            )
            print(f"  [{page_id}] {title}")
            print(f"    Last modified: {last_modified}")
            print()


if __name__ == "__main__":
    asyncio.run(main())
