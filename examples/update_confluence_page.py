"""
update_confluence_page.py

Update an existing Confluence page via the Atlassian MCP server.

# WARNING: This script performs a REAL write operation against your Atlassian
# instance. It will modify an existing Confluence page. Verify PAGE_ID and
# PAGE_VERSION below before running — using a wrong PAGE_ID will update the
# wrong page; using a wrong PAGE_VERSION will cause a version conflict error.

Which MCP tool is used:
  update_confluence_page – accepts pageId, title, content (Markdown), and
  version; returns the updated page object as JSON.

Usage:
  python examples/update_confluence_page.py

Environment variables required (set in .env):
  ATLASSIAN_BASE_URL   – e.g. https://your-domain.atlassian.net
  ATLASSIAN_EMAIL      – your Atlassian account email
  ATLASSIAN_API_TOKEN  – personal API token from Atlassian account settings
"""

import asyncio
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from mcp_client import create_atlassian_client


# ---------------------------------------------------------------------------
# Page constants – edit these before running
# ---------------------------------------------------------------------------

PAGE_ID      = "458753"          # replace with the real Confluence page ID
PAGE_TITLE   = "PAGE-1"
PAGE_CONTENT = "Updated body content in Markdown"
PAGE_VERSION = 2                    # must be the current page version + 1


# ---------------------------------------------------------------------------
# Core logic
# ---------------------------------------------------------------------------

async def main() -> int:
    async with create_atlassian_client() as session:
        print(f"Updating Confluence page: {PAGE_ID}\n")

        try:
            result = await session.call_tool(
                "update_confluence_page",
                {
                    "pageId": PAGE_ID,
                    "title": PAGE_TITLE,
                    "content": PAGE_CONTENT,
                    "version": PAGE_VERSION,
                },
            )
        except Exception as exc:
            print(f"Error calling update_confluence_page: {exc}", file=sys.stderr)
            return 1

        if not result.content:
            print("No response content returned.", file=sys.stderr)
            return 1

        data = json.loads(result.content[0].text)  # type: ignore[union-attr]
        print(json.dumps(data, indent=2))
        return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
