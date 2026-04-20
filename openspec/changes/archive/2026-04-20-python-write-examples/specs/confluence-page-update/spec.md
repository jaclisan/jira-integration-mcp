## ADDED Requirements

### Requirement: Update Confluence page via MCP
`examples/update_confluence_page.py` SHALL call the `update_confluence_page` MCP tool with `pageId`, `title`, `content`, and `version` fields, and print the parsed JSON result to stdout.

#### Scenario: Script runs with placeholder values
- **WHEN** `python examples/update_confluence_page.py` is executed with valid Atlassian credentials in the environment
- **THEN** the script calls `update_confluence_page` with `pageId`, `title`, `content`, and `version` and prints the JSON response to stdout

#### Scenario: Script exits cleanly on success
- **WHEN** the MCP tool call succeeds
- **THEN** the script exits with code 0

#### Scenario: Version field is documented as current + 1
- **WHEN** a user reads the script source
- **THEN** the `PAGE_VERSION` constant has an inline comment explaining it must be set to the current page version + 1

#### Scenario: Script includes safety warning
- **WHEN** a user reads the script source
- **THEN** a prominent `# WARNING` comment at the top explains that this performs a real write operation and that `PAGE_ID` must be verified before running
