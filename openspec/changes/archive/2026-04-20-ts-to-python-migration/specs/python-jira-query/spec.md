## MODIFIED Requirements

### Requirement: JQL-based issue querying via MCP
The script SHALL be located at `examples/jira_query.py` (moved from `examples/python/jira_query.py`). It SHALL accept an optional JQL string (CLI argument or `JIRA_PROJECT_KEY` env var fallback) and an optional `maxResults` integer, then call the `search_jira_issues` MCP tool and print the results. The script SHALL import `create_atlassian_client` from `src.mcp_client` via `sys.path` injection.

#### Scenario: Run from project root
- **WHEN** the user runs `python examples/jira_query.py` from the project root
- **THEN** the script executes successfully and queries Jira

#### Scenario: Default JQL with project key env var
- **WHEN** no CLI arguments are given and `JIRA_PROJECT_KEY` is set
- **THEN** the script queries `project = <JIRA_PROJECT_KEY> ORDER BY created DESC` with `maxResults=10`

#### Scenario: Custom JQL via CLI
- **WHEN** the user passes a JQL string as the first CLI argument
- **THEN** the script uses that JQL string exactly

#### Scenario: Custom maxResults via CLI
- **WHEN** the user passes an integer as the second CLI argument
- **THEN** the script uses that integer as `maxResults`

### Requirement: Result formatting
The script SHALL print each returned issue's `key`, `summary`, `status`, and a truncated description (≤200 chars) to stdout.

#### Scenario: Issues returned
- **WHEN** the MCP tool returns one or more issues
- **THEN** each issue is printed with key, summary, status name, and description excerpt

#### Scenario: No issues returned
- **WHEN** the MCP tool returns an empty list
- **THEN** the script prints a human-readable "no issues found" message and exits with code 0

### Requirement: Error handling
The script SHALL catch tool invocation errors, print a descriptive message to stderr, and exit with a non-zero code.

#### Scenario: Tool invocation fails
- **WHEN** `search_jira_issues` raises an exception
- **THEN** the error message is written to stderr and the process exits with code 1
