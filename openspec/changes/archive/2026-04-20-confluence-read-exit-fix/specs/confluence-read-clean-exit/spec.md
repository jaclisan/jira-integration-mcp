## ADDED Requirements

### Requirement: Clean exit on page not found
`confluence_read.py` SHALL exit with code 1 and print a human-readable error message to stderr when the requested Confluence page does not exist, without printing a Python traceback.

#### Scenario: Page does not exist in the given space
- **WHEN** `search_confluence_pages` returns an empty results list for the given space and title
- **THEN** the script prints `Page not found: "<title>" in space "<space>"` to stderr and exits with code 1 without any traceback

#### Scenario: MCP tool returns isError=True for page search
- **WHEN** `call_tool("search_confluence_pages", ...)` returns a result with `isError=True`
- **THEN** the script prints the error text to stderr and exits with code 1 without any traceback

### Requirement: Clean exit on page read failure
`confluence_read.py` SHALL exit with code 1 and print a human-readable error message to stderr when reading page content fails, without printing a Python traceback.

#### Scenario: MCP tool returns isError=True for page read
- **WHEN** `call_tool("read_confluence_page", ...)` returns a result with `isError=True`
- **THEN** the script prints the error text to stderr and exits with code 1 without any traceback

### Requirement: Clean exit on success
`confluence_read.py` SHALL exit with code 0 after successfully printing the page content.

#### Scenario: Page found and content printed
- **WHEN** the page is found and its content is printed to stdout
- **THEN** the script exits with code 0
