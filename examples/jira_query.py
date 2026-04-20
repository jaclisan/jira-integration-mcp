"""
jira_query.py

Query Jira issues using JQL via the Atlassian MCP server.

Which MCP tool is used:
  search_jira_issues – accepts a JQL string and maxResults, returns a JSON
  payload with an "issues" array of Jira issue objects.

Usage:
  python jira_query.py [jql] [maxResults]

Examples:
  python jira_query.py
  python jira_query.py "project = DEMO ORDER BY created DESC" 5
  python jira_query.py "assignee = currentUser() AND status != Done"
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

DEFAULT_PROJECT = os.environ.get("JIRA_PROJECT_KEY", "DEMO")
_jql = sys.argv[1] if len(sys.argv) > 1 else f"project = {DEFAULT_PROJECT} ORDER BY created DESC"
_max_results = int(sys.argv[2]) if len(sys.argv) > 2 else 10


# ---------------------------------------------------------------------------
# Helper: extract a human-readable description from a Jira field value.
# Jira Cloud returns descriptions in Atlassian Document Format (ADF) – a
# nested JSON structure.  Older or simpler responses may be plain strings.
# ---------------------------------------------------------------------------

def _extract_description(description: object) -> str:
    """Return a plain-text excerpt (≤200 chars) from a Jira description field."""
    if description is None:
        return "(no description)"
    if isinstance(description, str):
        return description[:200]
    # ADF: {"type": "doc", "content": [{"type": "paragraph", "content": [{"type": "text", "text": "…"}]}]}
    try:
        adf = description  # already a dict at this point
        first_para = adf.get("content", [{}])[0].get("content", [])  # type: ignore[union-attr]
        text = "".join(node.get("text", "") for node in first_para)
        return text[:200] or "(no description)"
    except Exception:
        return "(no description)"


# ---------------------------------------------------------------------------
# Core logic
# ---------------------------------------------------------------------------

async def main() -> int:
    # create_atlassian_client is an async context manager that spawns the
    # mcp-atlassian subprocess and performs the MCP handshake.
    async with create_atlassian_client() as session:
        print(f"Querying Jira: {_jql}\n")

        # Call the MCP tool – this sends a JSON-RPC "tools/call" request to
        # the mcp-atlassian subprocess and waits for the response.
        try:
            result = await session.call_tool(
                "search_jira_issues",
                {"jql": _jql, "maxResults": _max_results},
            )
        except Exception as exc:
            print(f"Error calling search_jira_issues: {exc}", file=sys.stderr)
            return 1

        # The MCP response content is a list of content blocks; the first block
        # carries the JSON payload as a plain text string.
        if result.isError:
            error_text = result.content[0].text if result.content else "(no details)"
            print(f"Jira API error: {error_text}", file=sys.stderr)
            return 1

        if not result.content:
            print("No issues returned.")
            return 0

        try:
            raw = json.loads(result.content[0].text)
            issues: list[dict] = raw.get("issues", raw) if isinstance(raw, dict) else raw
        except (json.JSONDecodeError, AttributeError):
            # Fallback: print raw text if the response is not JSON
            print(result.content[0].text)
            return 0

        if not issues:
            print("No issues found.")
            return 0

        print(f"Found {len(issues)} issue(s):\n")
        for issue in issues:
            fields = issue.get("fields", {})
            key = issue.get("key", "?")
            summary = fields.get("summary", "(no summary)")
            status = fields.get("status", "Unknown")
            description = _extract_description(fields.get("description"))
            print(f"  [{key}] {summary}")
            print(f"    Status:      {status}")
            print(f"    Description: {description}")
            print()

    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
