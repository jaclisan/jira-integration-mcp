## ADDED Requirements

### Requirement: Space page listing via MCP
The script SHALL be located at `examples/confluence_list.py`. It SHALL accept an optional Confluence space key (CLI argument or `CONFLUENCE_SPACE_KEY` env var, defaulting to `~personal`) and call the `search_confluence_pages` MCP tool with a CQL query ordering pages by `lastmodified DESC`, limited to 20 results. The script SHALL import `create_atlassian_client` from `src.mcp_client` via `sys.path` injection.

#### Scenario: Run from project root
- **WHEN** the user runs `python examples/confluence_list.py` from the project root
- **THEN** the script executes successfully and lists Confluence pages

#### Scenario: Default space key
- **WHEN** no CLI argument and no `CONFLUENCE_SPACE_KEY` env var are provided
- **THEN** the script lists pages in the `~personal` space

#### Scenario: Space key from CLI
- **WHEN** a space key is passed as the first CLI argument
- **THEN** the script lists pages in that space

### Requirement: Page list output format
The script SHALL print each page's `id`, `title`, and last-modified timestamp to stdout.

#### Scenario: Pages found
- **WHEN** the MCP tool returns one or more pages
- **THEN** each page is printed with its id, title, and last-modified date/time

#### Scenario: No pages found
- **WHEN** the MCP tool returns an empty list
- **THEN** the script prints a human-readable "no pages found" message and exits with code 0

### Requirement: Error handling
The script SHALL catch tool invocation errors, print a descriptive message to stderr, and exit with a non-zero code.

#### Scenario: Tool invocation fails
- **WHEN** `search_confluence_pages` raises an exception
- **THEN** the error message is written to stderr and the process exits with code 1
