## ADDED Requirements

### Requirement: Page lookup by space and title via MCP
The script SHALL be located at `examples/confluence_read.py`. It SHALL require a space key and page title (CLI arguments), call `search_confluence_pages` with a CQL query `space = "<key>" AND title = "<title>"` (limit 1), extract the page ID from the result, then call `get_confluence_page` (or equivalent) with the page ID to retrieve full content. The script SHALL import `create_atlassian_client` from `src.mcp_client` via `sys.path` injection.

#### Scenario: Run from project root
- **WHEN** the user runs `python examples/confluence_read.py MYSPACE "Title"` from the project root
- **THEN** the script executes successfully and reads the page

#### Scenario: Page found and content retrieved
- **WHEN** a matching page exists in the given space
- **THEN** the script prints the page title, version/last-modified date, and body text (storage or view format)

#### Scenario: Page not found
- **WHEN** no page matches the given space key and title
- **THEN** the script prints a descriptive error to stderr and exits with code 1

#### Scenario: Missing CLI arguments
- **WHEN** space key or page title is not provided as a CLI argument
- **THEN** the script prints a usage hint and exits with code 1

### Requirement: Body content extraction
The script SHALL extract and print the page body in plain text (stripping HTML/storage markup) or raw storage format, limited to a reasonable length for terminal output.

#### Scenario: Body present
- **WHEN** the page body is returned by the MCP tool
- **THEN** the first 500 characters of the body value are printed

#### Scenario: Body absent
- **WHEN** the page body field is missing or empty
- **THEN** the script prints "(no body content)" instead

### Requirement: Error handling
The script SHALL catch tool invocation errors at each step, print a descriptive message to stderr, and exit with a non-zero code.

#### Scenario: Search tool fails
- **WHEN** `search_confluence_pages` raises an exception
- **THEN** the error is written to stderr and the process exits with code 1

#### Scenario: Page retrieval tool fails
- **WHEN** the page content retrieval tool raises an exception
- **THEN** the error is written to stderr and the process exits with code 1
