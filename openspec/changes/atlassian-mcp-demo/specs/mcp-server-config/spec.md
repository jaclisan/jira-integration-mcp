## ADDED Requirements

### Requirement: MCP server starts with valid Atlassian credentials
The system SHALL start the Atlassian MCP server process only when all required environment variables are present and non-empty: `ATLASSIAN_EMAIL`, `ATLASSIAN_API_TOKEN`, `JIRA_BASE_URL`, and `CONFLUENCE_BASE_URL`.

#### Scenario: Server starts successfully with all required env vars set
- **WHEN** all four required environment variables are set to non-empty values
- **THEN** the MCP server process starts without error and is ready to accept tool calls

#### Scenario: Server fails to start when a required env var is missing
- **WHEN** any of the required environment variables is absent or empty
- **THEN** the MCP server exits with a non-zero exit code and an error message naming the missing variable

---

### Requirement: Credentials are never stored in source control
The system SHALL provide a `.env.example` file with placeholder values and a `.gitignore` entry that excludes `.env` from version control.

#### Scenario: .env file is git-ignored
- **WHEN** a `.env` file exists in the project root
- **THEN** `git status` does not list `.env` as a tracked or untracked file

#### Scenario: .env.example is present and committed
- **WHEN** the repository is cloned fresh
- **THEN** `.env.example` exists and contains all required variable names with placeholder values

---

### Requirement: Atlassian API Token authentication is used for all requests
The system SHALL authenticate to Atlassian Cloud REST APIs using HTTP Basic Auth where the username is `ATLASSIAN_EMAIL` and the password is `ATLASSIAN_API_TOKEN`.

#### Scenario: Authenticated request returns HTTP 200
- **WHEN** the MCP server sends a request to Atlassian Cloud with valid credentials
- **THEN** the response status is 200 and contains expected JSON data

#### Scenario: Invalid credentials return an authentication error
- **WHEN** the MCP server sends a request with an invalid API token
- **THEN** the Atlassian API returns HTTP 401 and the MCP server surfaces the error to the client
