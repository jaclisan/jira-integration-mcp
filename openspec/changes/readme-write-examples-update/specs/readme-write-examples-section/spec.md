## ADDED Requirements

### Requirement: Write examples documented in Running the Examples
The README "Running the Examples" section SHALL include a "Write operations (optional)" subsection that documents `create_jira_issue.py` and `update_confluence_page.py` with `python examples/...` usage commands and representative expected output.

#### Scenario: User reads Running the Examples section
- **WHEN** a user reads the "Running the Examples" section of the README
- **THEN** they see a "Write operations (optional)" subsection with `python examples/create_jira_issue.py` and `python examples/update_confluence_page.py` commands

#### Scenario: Write subsection includes expected output
- **WHEN** the write operations subsection is rendered
- **THEN** each script has a representative expected output block showing the JSON response shape

#### Scenario: Write subsection includes a warning
- **WHEN** a user reads the write operations subsection
- **THEN** a warning note explains that these scripts perform real writes and that constants must be set before running

### Requirement: Optional Write Operations section references scripts
The README "Optional: Write Operations" section SHALL reference `examples/create_jira_issue.py` and `examples/update_confluence_page.py` with run commands instead of raw inline `session.call_tool()` code snippets.

#### Scenario: User reads Optional Write Operations section
- **WHEN** a user reads the "Optional: Write Operations" section
- **THEN** they see `python examples/create_jira_issue.py` and `python examples/update_confluence_page.py` as the primary usage instructions
