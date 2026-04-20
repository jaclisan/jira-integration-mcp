## Why

The README's "Optional: Write Operations" section shows inline code snippets for `create_jira_issue` and `update_confluence_page`, but there are no runnable example scripts for these tools. Users who want to test or extend write operations have no equivalent starting point to the existing read examples (`jira_query.py`, `confluence_read.py`).

## What Changes

- Add `examples/create_jira_issue.py` — a runnable script that creates a Jira issue via the `create_jira_issue` MCP tool and prints the parsed JSON result.
- Add `examples/update_confluence_page.py` — a runnable script that updates an existing Confluence page via the `update_confluence_page` MCP tool and prints the parsed JSON result.
- Both scripts follow the existing async `session.call_tool()` pattern used across all other examples.

## Capabilities

### New Capabilities

- `jira-issue-create`: Create a Jira issue via MCP, covering required fields (projectKey, issueType, summary, description, priority) and result parsing.
- `confluence-page-update`: Update a Confluence page via MCP, covering required fields (pageId, title, content, version) and result parsing.

### Modified Capabilities

## Impact

- Two new files added under `examples/` — no changes to `src/` or existing examples.
- No new dependencies — same `mcp`, `python-dotenv` stack.
- README's write operations section references these scripts once they exist.
