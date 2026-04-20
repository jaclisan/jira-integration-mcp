## ADDED Requirements

### Requirement: Client can execute a combined Jira + Confluence workflow via MCP
The system SHALL provide an example script that chains multiple MCP tool calls: first querying Jira issues by JQL, then retrieving related Confluence pages whose titles match issue summaries or a configured search term, and returning a combined result set.

#### Scenario: Combined workflow returns Jira issues and correlated Confluence pages
- **WHEN** the client runs the combined workflow script with a valid JQL query and a Confluence space key
- **THEN** the script outputs a list of Jira issues and, for each issue whose summary matches a Confluence page title, the corresponding page metadata

#### Scenario: No Confluence correlation found still returns Jira results
- **WHEN** the client runs the combined workflow script and no Confluence pages match any Jira issue summary
- **THEN** the script outputs the Jira issues with an empty correlation field, without error

---

### Requirement: Combined workflow uses only MCP tool calls, not direct API calls
The system SHALL implement the combined workflow exclusively through the MCP client SDK's `callTool` method, with no direct HTTP requests to Atlassian REST APIs from the workflow script.

#### Scenario: All Atlassian calls go through MCP tools
- **WHEN** the combined workflow script is executed
- **THEN** all Atlassian data is fetched via MCP tool calls and no `fetch`/`axios`/`http` calls to `atlassian.net` are made directly in the script

---

### Requirement: Combined workflow script is self-contained and runnable with a single command
The system SHALL provide a combined workflow script that can be executed with `npx tsx examples/combined-workflow.ts` after credentials are configured, with no additional build steps.

#### Scenario: Script runs end-to-end with valid credentials
- **WHEN** the `.env` file contains valid credentials and the user runs `npx tsx examples/combined-workflow.ts`
- **THEN** the script completes successfully and prints the combined Jira + Confluence result to stdout
