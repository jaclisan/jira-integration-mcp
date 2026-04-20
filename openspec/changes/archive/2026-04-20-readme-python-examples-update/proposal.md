## Why

The README currently describes this project as TypeScript-only: the architecture diagram, prerequisites, authentication flow, and "Running the Examples" section all reference `tsx`/Node.js exclusively, and the Python examples are only mentioned in an appended section at the bottom. Developers who open the README get an incomplete picture of the project's full capabilities. Now that Python examples exist and are production-ready, the README should reflect both languages as first-class options.

## What Changes

- Update the architecture diagram to show both TypeScript and Python clients
- Update the "What this demonstrates" bullets to mention Python
- Update the "Prerequisites" section to include Python 3.10+ as an optional runtime
- Add a Python column/variant to the "Tool call pattern" section
- Restructure "Running the Examples" to present TypeScript and Python commands side-by-side for each operation
- Update the "Authentication Flow" narrative to reference Python's `create_atlassian_client` alongside TypeScript's `createAtlassianClient`
- Remove the disconnected "Python Examples" appendix and merge its content into the relevant sections above
- Keep the project structure description accurate (mention `examples/python/`)

## Capabilities

### New Capabilities

<!-- No new capabilities are introduced — this is documentation-only -->

### Modified Capabilities

- `python-mcp-client`: The README section describing how to initialize the MCP client now covers Python (`create_atlassian_client` + `async with`) alongside TypeScript
- `python-jira-query`: Jira query run commands now include the Python variant
- `python-confluence-list`: Confluence list run commands now include the Python variant
- `python-confluence-read`: Confluence read run commands now include the Python variant
- `python-combined-workflow`: Combined workflow run commands now include the Python variant

## Impact

- Only `README.md` is affected — no source code changes
- Existing TypeScript commands are preserved unchanged
- Python prerequisites are optional (only needed if running Python examples)
