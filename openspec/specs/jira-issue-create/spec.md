## ADDED Requirements

### Requirement: Create Jira issue via MCP
`examples/create_jira_issue.py` SHALL call the `create_jira_issue` MCP tool with a valid set of issue fields and print the parsed JSON result to stdout.

#### Scenario: Script runs with placeholder values
- **WHEN** `python examples/create_jira_issue.py` is executed with valid Atlassian credentials in the environment
- **THEN** the script calls `create_jira_issue` with `projectKey`, `issueType`, `summary`, `description`, and `priority` fields and prints the JSON response to stdout

#### Scenario: Script exits cleanly on success
- **WHEN** the MCP tool call succeeds
- **THEN** the script exits with code 0

#### Scenario: Script includes safety warning
- **WHEN** a user reads the script source
- **THEN** a prominent `# WARNING` comment at the top explains that this performs a real write operation
