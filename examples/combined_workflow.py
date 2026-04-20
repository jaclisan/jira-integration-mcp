"""
combined_workflow.py

Combined Jira + Confluence workflow via the Atlassian MCP server.

What this script does:
  1. Fetches Jira issues matching a JQL query (search_jira_issues).
  2. For each issue, searches for a Confluence page whose title matches the
     issue summary (search_confluence_pages).
  3. Prints a correlated report showing each Jira issue alongside its
     Confluence page match (or lack thereof).

All Atlassian data access goes through MCP session.call_tool() – no direct
HTTP calls are made to Atlassian APIs.

Which MCP tools are used:
  search_jira_issues      – returns Jira issues matching a JQL expression.
  search_confluence_pages – returns Confluence pages matching a CQL expression.

Usage:
  python combined_workflow.py [jql] [confluenceSpaceKey]

Examples:
  python combined_workflow.py
  python combined_workflow.py "project = DEMO" MYSPACE
"""

import asyncio
import json
import os
import sys
from typing import TypedDict

from mcp import ClientSession

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from mcp_client import create_atlassian_client


# ---------------------------------------------------------------------------
# CLI argument parsing
# ---------------------------------------------------------------------------

DEFAULT_PROJECT = os.environ.get("JIRA_PROJECT_KEY", "DEMO")
_jql = (
    sys.argv[1]
    if len(sys.argv) > 1
    else f"project = {DEFAULT_PROJECT} ORDER BY created DESC"
)
_space_key = (
    sys.argv[2]
    if len(sys.argv) > 2
    else os.environ.get("CONFLUENCE_SPACE_KEY", "~personal")
)


# ---------------------------------------------------------------------------
# Types
# ---------------------------------------------------------------------------

class CorrelatedResult(TypedDict):
    jira_key: str
    summary: str
    status: str
    confluence_match: str  # page title, "(no match)", or "(lookup error)"


# ---------------------------------------------------------------------------
# Helpers – each uses the shared session so no extra connections are opened
# ---------------------------------------------------------------------------

async def fetch_jira_issues(session: ClientSession, jql: str) -> list[dict]:
    """Call search_jira_issues and return the issues list."""
    result = await session.call_tool(
        "search_jira_issues",
        {"jql": jql, "maxResults": 10},
    )
    if not result.content:
        return []
    try:
        raw = json.loads(result.content[0].text) # type: ignore
        issues = raw.get("issues", raw) if isinstance(raw, dict) else raw
        return issues if isinstance(issues, list) else []
    except (json.JSONDecodeError, AttributeError):
        return []


async def find_confluence_page(
    session: ClientSession, space_key: str, title: str
) -> dict | None | str:
    """Search for a Confluence page by space + title.

    Returns:
      dict   – the first matching page object.
      None   – no page found.
      "error" – the MCP tool call failed.
    """
    cql = f'space = "{space_key}" AND title = "{title}"'
    try:
        result = await session.call_tool(
            "search_confluence_pages",
            {"cql": cql, "limit": 1},
        )
    except Exception:
        return "error"

    if not result.content:
        return None
    try:
        raw = json.loads(result.content[0].text) # pyright: ignore[reportAttributeAccessIssue]
        results: list[dict] = raw.get("results", raw) if isinstance(raw, dict) else raw
        return results[0] if results else None
    except (json.JSONDecodeError, AttributeError, IndexError):
        return None


# ---------------------------------------------------------------------------
# Main workflow
# ---------------------------------------------------------------------------

async def main() -> int:
    # A single shared session is used for all tool calls – this avoids the
    # overhead of reconnecting for each issue's Confluence lookup.
    async with create_atlassian_client() as session:
        print(f"Jira JQL:          {_jql}")
        print(f"Confluence space:  {_space_key}\n")

        # ── Step 1: Fetch Jira issues ────────────────────────────────────────
        try:
            issues = await fetch_jira_issues(session, _jql)
        except Exception as exc:
            print(f"Error fetching Jira issues: {exc}", file=sys.stderr)
            return 1

        if not issues:
            print("No issues found.")
            return 0

        # ── Step 2: Correlate each issue with a Confluence page ──────────────
        correlated: list[CorrelatedResult] = []
        for issue in issues:
            fields = issue.get("fields", {})
            key = issue.get("key", "?")
            summary = fields.get("summary", "(no summary)")
            status = fields.get("status", "Unknown")

            page = await find_confluence_page(session, _space_key, summary)

            if page == "error":
                confluence_match = "(lookup error)"
            elif page is None:
                confluence_match = "(no match)"
            else:
                page_title = page.get("title", "(untitled)") # pyright: ignore[reportAttributeAccessIssue]
                page_id = page.get("id", "?")# pyright: ignore[reportAttributeAccessIssue]
                last_modified = (
                    page.get("version", {}).get("when")# pyright: ignore[reportAttributeAccessIssue]
                    or page.get("history", {}).get("lastUpdated", {}).get("when")# pyright: ignore[reportAttributeAccessIssue]
                    or "unknown"
                )
                confluence_match = f"{page_title} [id={page_id}, modified={last_modified}]"

            correlated.append(
                CorrelatedResult(
                    jira_key=key,
                    summary=summary,
                    status=status,
                    confluence_match=confluence_match,
                )
            )

        # ── Step 3: Print report ─────────────────────────────────────────────
        print(f"{'KEY':<12} {'STATUS':<16} {'SUMMARY':<40} CONFLUENCE MATCH")
        print("─" * 100)
        for row in correlated:
            summary_excerpt = row["summary"][:38] + ".." if len(row["summary"]) > 40 else row["summary"]
            print(
                f"{row['jira_key']:<12} {row['status']:<16} {summary_excerpt:<40} {row['confluence_match']}"
            )

        return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
