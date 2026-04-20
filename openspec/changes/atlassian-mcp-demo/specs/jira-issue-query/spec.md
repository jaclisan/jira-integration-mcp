## ADDED Requirements

### Requirement: Client can query Jira issues using JQL
The system SHALL expose an MCP tool that accepts a JQL string and returns a list of matching Jira issues, each containing at minimum: `key`, `summary`, `status`, and `description`.

#### Scenario: JQL query returns matching issues
- **WHEN** the client calls the Jira query MCP tool with a valid JQL string (e.g., `project = DEMO ORDER BY created DESC`)
- **THEN** the tool returns a list of issues where each issue contains `key`, `summary`, `status.name`, and `description` fields

#### Scenario: JQL query with no results returns an empty list
- **WHEN** the client calls the Jira query MCP tool with a JQL string that matches no issues
- **THEN** the tool returns an empty list without error

#### Scenario: Invalid JQL returns a structured error
- **WHEN** the client calls the Jira query MCP tool with syntactically invalid JQL
- **THEN** the tool returns a structured error message describing the JQL parsing failure

---

### Requirement: Jira query results are paginated and bounded
The system SHALL limit Jira query results to a configurable maximum (default: 50 issues) to avoid exceeding free-tier rate limits.

#### Scenario: Default page size caps results at 50
- **WHEN** the client calls the Jira query MCP tool without specifying a page size and the project has more than 50 issues
- **THEN** the tool returns at most 50 issues

#### Scenario: Client can override the page size up to the maximum
- **WHEN** the client calls the Jira query MCP tool with a `maxResults` parameter of 10
- **THEN** the tool returns at most 10 issues
