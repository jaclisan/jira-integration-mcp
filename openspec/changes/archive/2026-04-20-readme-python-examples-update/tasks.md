## 1. Header and Architecture

- [x] 1.1 Update the ASCII architecture diagram label from `example script (tsx)` to `example script (TypeScript / Python)`
- [x] 1.2 Add "Python 3.10+ examples for Python users" to the "What this demonstrates" bullet list

## 2. Prerequisites

- [x] 2.1 Add a "For Python examples" sub-item under Prerequisites listing Python 3.10+ (`python --version`)
- [x] 2.2 Verify Node.js prerequisite wording is preserved as-is

## 3. Authentication Flow

- [x] 3.1 Add a Python authentication flow description alongside the existing TypeScript flow narrative, referencing `create_atlassian_client`, `load_dotenv()`, and `async with` session teardown

## 4. Tool Call Pattern

- [x] 4.1 Add a Python code block to the "Tool call pattern" section showing `await session.call_tool(name, arguments)` and `result.content[0].text` parsing

## 5. Running the Examples

- [x] 5.1 Add `#### TypeScript` and `#### Python` sub-headings to the "Query Jira issues" subsection, with Python commands `python jira_query.py [jql] [maxResults]`
- [x] 5.2 Add `#### TypeScript` and `#### Python` sub-headings to the "List Confluence pages in a space" subsection, with Python command `python confluence_list.py [spaceKey]`
- [x] 5.3 Add `#### TypeScript` and `#### Python` sub-headings to the "Read a specific Confluence page" subsection, with Python command `python confluence_read.py <spaceKey> "<title>"`
- [x] 5.4 Add `#### TypeScript` and `#### Python` sub-headings to the "Combined Jira + Confluence workflow" subsection, with Python command `python combined_workflow.py [jql] [spaceKey]`
- [x] 5.5 Update the "List available MCP tools (diagnostic)" note to mention the Python `diagnostics=True` parameter

## 6. Project Structure

- [x] 6.1 Add a brief mention of `examples/python/` (mcp_client.py + four scripts) near the "Running the Examples" intro or in a dedicated project structure note

## 7. Remove Python Appendix

- [x] 7.1 Delete the standalone `## Python Examples` section from the bottom of `README.md` (its content will have been merged into the sections above)
