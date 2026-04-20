## MODIFIED Requirements

### Requirement: Client initialization from environment variables
The module SHALL be located at `src/mcp_client.py` (moved from `examples/python/mcp_client.py`). It SHALL export a `create_atlassian_client` coroutine that reads `ATLASSIAN_BASE_URL`, `ATLASSIAN_EMAIL`, and `ATLASSIAN_API_TOKEN` from environment variables and raises a descriptive `EnvironmentError` if any are missing.

#### Scenario: All variables present
- **WHEN** all three required environment variables are set
- **THEN** the coroutine returns a connected `mcp.ClientSession` without raising an error

#### Scenario: Missing environment variable
- **WHEN** one or more required environment variables are absent
- **THEN** the coroutine raises an `EnvironmentError` naming each missing variable

### Requirement: MCP server subprocess spawning
The client at `src/mcp_client.py` SHALL spawn the `mcp-atlassian` npm package as a subprocess via stdio transport, passing the required environment variables to the child process.

#### Scenario: Subprocess launched
- **WHEN** `create_atlassian_client` is called with valid credentials
- **THEN** a subprocess running `npx mcp-atlassian` is started and the session is connected

### Requirement: Diagnostics mode
The client SHALL accept an optional `diagnostics` boolean parameter; when `True`, it SHALL list all available MCP tools to stdout after connecting.

#### Scenario: Diagnostics enabled
- **WHEN** `create_atlassian_client(diagnostics=True)` is called
- **THEN** the connected tool names and descriptions are printed to stdout

#### Scenario: Diagnostics disabled (default)
- **WHEN** `create_atlassian_client()` is called without arguments
- **THEN** no tool listing is printed

### Requirement: Session lifetime management
The module SHALL expose the session as an async context manager so callers can use `async with` for automatic teardown.

#### Scenario: Automatic teardown on exit
- **WHEN** the `async with` block exits (normally or via exception)
- **THEN** the MCP session and subprocess are cleanly shut down

## ADDED Requirements

### Requirement: Import path available to example scripts
Example scripts under `examples/` SHALL be able to import `create_atlassian_client` from `src.mcp_client` by injecting the project root into `sys.path`, OR by having the package installed via `pip install -e .`.

#### Scenario: sys.path injection
- **WHEN** an example script runs from the project root with `python examples/<script>.py`
- **THEN** `from mcp_client import create_atlassian_client` resolves successfully via `sys.path` manipulation
