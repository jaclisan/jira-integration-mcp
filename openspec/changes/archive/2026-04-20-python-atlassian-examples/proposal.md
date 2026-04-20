## Why

The existing Atlassian MCP demo examples are written in TypeScript, limiting accessibility for Python-first teams. Converting them to Python provides equivalent proof-of-concept coverage for teams whose toolchains, ML pipelines, or automation scripts are Python-based, without introducing any new MCP server changes or new Atlassian functionality.

## What Changes

- Add a Python MCP client abstraction that mirrors the TypeScript `createAtlassianClient` setup (stdio transport, env-var credentials, optional diagnostics)
- Add a Python Jira example: query issues via JQL and print key, summary, status, and description
- Add a Python Confluence list example: list pages in a space ordered by last modified
- Add a Python Confluence read example: find a page by space + title, then retrieve and print its full content
- Add a Python combined-workflow example: fetch Jira issues and correlate each with a matching Confluence page by title
- Add Python project scaffolding (`requirements.txt` or `pyproject.toml`) and a short README section on running the examples

## Capabilities

### New Capabilities

- `python-mcp-client`: Python MCP client setup — stdio transport, env-var validation, tool invocation helper
- `python-jira-query`: Python script that queries Jira issues by JQL via MCP and prints results
- `python-confluence-list`: Python script that lists Confluence space pages via MCP
- `python-confluence-read`: Python script that reads a specific Confluence page by space + title via MCP
- `python-combined-workflow`: Python orchestration script that chains Jira issue fetch with Confluence page correlation via MCP

### Modified Capabilities

<!-- No existing capabilities are being modified -->

## Impact

- No changes to the MCP server, TypeScript examples, or existing source files
- Requires Python 3.10+ and the `mcp` Python SDK (or equivalent lightweight client)
- Credentials remain identical: `ATLASSIAN_BASE_URL`, `ATLASSIAN_EMAIL`, `ATLASSIAN_API_TOKEN` from environment variables
- New files live under `examples/python/` to avoid collisions with existing TypeScript examples
- No new Atlassian API scopes or permissions required beyond what the TypeScript examples already use
