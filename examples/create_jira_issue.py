"""
create_jira_issue.py

Create a Jira issue via the Atlassian MCP server.

# WARNING: This script performs a REAL write operation against your Atlassian
# instance. It will create an actual Jira issue. Verify PROJECT_KEY and
# other constants below before running.

Which MCP tool is used:
  create_jira_issue – accepts projectKey, issueType, summary, description,
  and priority; returns the created issue object as JSON.

Usage:
  python examples/create_jira_issue.py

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
# Issue constants – edit these before running
# ---------------------------------------------------------------------------

PROJECT_KEY = os.environ.get("JIRA_PROJECT_KEY", "DEMO")
ISSUE_TYPE  = "Task"
SUMMARY     = "Test issue from MCP demo"
DESCRIPTION = "Created via mcp-atlassian Python example."
PRIORITY    = "Medium"


# ---------------------------------------------------------------------------
# Core logic
# ---------------------------------------------------------------------------

async def main() -> int:
    async with create_atlassian_client() as session:
        print(f"Creating Jira issue in project: {PROJECT_KEY}\n")

        try:
            result = await session.call_tool(
                "create_jira_issue",
                {
                    "projectKey": PROJECT_KEY,
                    "issueType": ISSUE_TYPE,
                    "summary": SUMMARY,
                    "description": DESCRIPTION,
                    "priority": PRIORITY,
                },
            )
        except Exception as exc:
            print(f"Error calling create_jira_issue: {exc}", file=sys.stderr)
            return 1

        if not result.content:
            print("No response content returned.", file=sys.stderr)
            return 1

        data = json.loads(result.content[0].text)  # type: ignore[union-attr]
        print(json.dumps(data, indent=2))
        return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
