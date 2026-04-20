## MODIFIED Requirements

### Requirement: Sequential Jira-to-Confluence workflow via MCP
The script SHALL be located at `examples/combined_workflow.py` (moved from `examples/python/combined_workflow.py`). It SHALL accept an optional JQL string and an optional Confluence space key, fetch up to 10 Jira issues, correlate each with a Confluence page by title, and print a report. The script SHALL import `create_atlassian_client` from `src.mcp_client` via `sys.path` injection.

#### Scenario: Run from project root
- **WHEN** the user runs `python examples/combined_workflow.py` from the project root
- **THEN** the script executes successfully using defaults from environment variables

#### Scenario: Matching Confluence page found for an issue
- **WHEN** a Confluence page with a title matching the issue summary exists in the given space
- **THEN** the report row shows the Jira key, summary, status, and the matched page ID, title, and last-modified date

#### Scenario: No matching Confluence page for an issue
- **WHEN** no Confluence page title matches the issue summary
- **THEN** the report row shows the Jira key, summary, status, and "(no match)"

#### Scenario: No Jira issues returned
- **WHEN** the JQL query returns zero issues
- **THEN** the script prints a human-readable "no issues found" message and exits with code 0

### Requirement: Single shared MCP session for all tool calls
The script SHALL reuse one `mcp.ClientSession` for all MCP tool calls across both Jira and Confluence operations within a single run.

#### Scenario: Multiple tool calls in one session
- **WHEN** the script makes both `search_jira_issues` and `search_confluence_pages` calls
- **THEN** all calls are made through the same session object without reconnecting

### Requirement: Report output format
The combined report SHALL be printed to stdout with a header line and one row per Jira issue.

#### Scenario: Report printed
- **WHEN** the workflow completes successfully
- **THEN** a formatted table is printed with key, status, summary, and Confluence correlation columns

### Requirement: Error resilience per issue
Per-issue Confluence lookups SHALL catch individual errors and record them as "(lookup error)" without aborting the entire workflow.

#### Scenario: One Confluence lookup fails
- **WHEN** `search_confluence_pages` fails for a single issue
- **THEN** that row shows "(lookup error)" and the remaining issues are still processed
