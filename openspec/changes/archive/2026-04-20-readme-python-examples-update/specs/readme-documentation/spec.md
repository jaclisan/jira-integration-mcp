## ADDED Requirements

### Requirement: Architecture diagram reflects both languages
`README.md` SHALL show an architecture diagram in which the client layer is labelled as `example script (TypeScript / Python)`, not as `example script (tsx)`.

#### Scenario: Diagram label updated
- **WHEN** a developer reads the architecture section
- **THEN** the diagram identifies both TypeScript and Python as supported client languages

### Requirement: Prerequisites list Python as optional runtime
`README.md` SHALL list Python 3.10+ as an optional prerequisite under a clearly-labelled "For Python examples" note, without removing the existing Node.js prerequisite.

#### Scenario: Python prerequisite present
- **WHEN** a developer reads the Prerequisites section
- **THEN** they see Python 3.10+ listed as required for the Python examples

#### Scenario: Node.js prerequisite preserved
- **WHEN** a developer reads the Prerequisites section
- **THEN** they still see Node.js 18+ listed as a requirement

### Requirement: Authentication flow covers Python client
`README.md` SHALL describe the Python authentication flow alongside the TypeScript flow, referencing `create_atlassian_client` and `async with` semantics.

#### Scenario: Python auth steps present
- **WHEN** a developer reads the Authentication Flow section
- **THEN** they see a numbered step sequence that covers the Python path (dotenv load → env validation → stdio session → tool call)

### Requirement: Tool call pattern shows both languages
`README.md` SHALL include a Python code example for the MCP tool call pattern alongside (or instead of) the TypeScript-only example in the "Tool call pattern" section.

#### Scenario: Python tool call example present
- **WHEN** a developer reads the Tool call pattern section
- **THEN** they see a Python snippet demonstrating `await session.call_tool(...)` and `result.content[0].text`

### Requirement: Running the Examples covers Python for every operation
Each operation subsection within "Running the Examples" SHALL include Python run commands (`python <script>.py ...`) alongside TypeScript commands (`npx tsx examples/<script>.ts ...`).

#### Scenario: Jira query — Python commands present
- **WHEN** a developer reads the "Query Jira issues" subsection
- **THEN** they see both `npx tsx examples/jira-query.ts` and `python jira_query.py` variants

#### Scenario: Confluence list — Python commands present
- **WHEN** a developer reads the "List Confluence pages" subsection
- **THEN** they see both TypeScript and Python run commands

#### Scenario: Confluence read — Python commands present
- **WHEN** a developer reads the "Read a specific Confluence page" subsection
- **THEN** they see both TypeScript and Python run commands

#### Scenario: Combined workflow — Python commands present
- **WHEN** a developer reads the "Combined Jira + Confluence workflow" subsection
- **THEN** they see both TypeScript and Python run commands

### Requirement: Standalone Python appendix removed
The standalone `## Python Examples` section at the bottom of `README.md` SHALL be removed once its content has been merged into the sections above.

#### Scenario: No duplicate Python section
- **WHEN** a developer reads the README top to bottom
- **THEN** Python information appears integrated throughout, not duplicated in a separate bottom section

### Requirement: Project structure mentions examples/python
`README.md` SHALL mention `examples/python/` (the shared `mcp_client.py` and the four Python scripts) in any section that describes the repository layout or file structure.

#### Scenario: examples/python listed
- **WHEN** a developer looks for where the Python files live
- **THEN** the README points to `examples/python/` with a brief description
