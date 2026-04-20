## 1. Project Scaffolding

- [x] 1.1 Create the `examples/python/` directory
- [x] 1.2 Add `examples/python/pyproject.toml` declaring `mcp` and `python-dotenv` as dependencies
- [x] 1.3 Add `examples/python/requirements.txt` with pinned versions of `mcp` and `python-dotenv`
- [x] 1.4 Add `examples/python/.gitkeep` (or leave empty if files are present)

## 2. MCP Client Module (`python-mcp-client`)

- [x] 2.1 Create `examples/python/mcp_client.py`
- [x] 2.2 Implement `_validate_env()` — checks `ATLASSIAN_BASE_URL`, `ATLASSIAN_EMAIL`, `ATLASSIAN_API_TOKEN`; raises `EnvironmentError` listing missing variables
- [x] 2.3 Implement `create_atlassian_client(diagnostics=False)` async context manager — spawns `npx mcp-atlassian` via stdio transport and yields the connected `mcp.ClientSession`
- [x] 2.4 Implement diagnostics branch: when `diagnostics=True`, call `session.list_tools()` and print each tool name and description

## 3. Jira Query Example (`python-jira-query`)

- [x] 3.1 Create `examples/python/jira_query.py`
- [x] 3.2 Parse CLI args: `argv[1]` → JQL (fallback: `project = <JIRA_PROJECT_KEY> ORDER BY created DESC`), `argv[2]` → `max_results` (default 10)
- [x] 3.3 Call `session.call_tool("search_jira_issues", {"jql": ..., "maxResults": ...})` and parse JSON response
- [x] 3.4 Implement `_extract_description()` to handle string and Atlassian Document Format (ADF) description fields, truncated to 200 chars
- [x] 3.5 Print formatted issue list (key, summary, status, description excerpt) or "no issues found"
- [x] 3.6 Handle tool invocation errors: print to stderr, exit code 1

## 4. Confluence List Example (`python-confluence-list`)

- [x] 4.1 Create `examples/python/confluence_list.py`
- [x] 4.2 Parse CLI args: `argv[1]` → space key (fallback: `CONFLUENCE_SPACE_KEY` env var, then `~personal`)
- [x] 4.3 Call `session.call_tool("search_confluence_pages", {"cql": ..., "limit": 20})` and parse JSON response
- [x] 4.4 Print page list (id, title, last-modified) or "no pages found"
- [x] 4.5 Handle tool invocation errors: print to stderr, exit code 1

## 5. Confluence Read Example (`python-confluence-read`)

- [x] 5.1 Create `examples/python/confluence_read.py`
- [x] 5.2 Validate CLI args (`argv[1]` = space key, `argv[2]` = page title); print usage and exit code 1 if missing
- [x] 5.3 Call `search_confluence_pages` with CQL `space = "<key>" AND title = "<title>"` (limit 1) and extract page ID
- [x] 5.4 Call the appropriate MCP tool to retrieve full page content by ID and extract body value
- [x] 5.5 Print page title, version/last-modified, and first 500 chars of body (or "(no body content)")
- [x] 5.6 Handle errors at each step: print to stderr, exit code 1

## 6. Combined Workflow Example (`python-combined-workflow`)

- [x] 6.1 Create `examples/python/combined_workflow.py`
- [x] 6.2 Parse CLI args: `argv[1]` → JQL (fallback: `project = <JIRA_PROJECT_KEY> ORDER BY created DESC`), `argv[2]` → Confluence space key (fallback: `CONFLUENCE_SPACE_KEY` or `~personal`)
- [x] 6.3 Implement `fetch_jira_issues(session, jql)` coroutine — calls `search_jira_issues`, returns list of issue dicts
- [x] 6.4 Implement `find_confluence_page(session, space_key, title)` coroutine — calls `search_confluence_pages`, returns first match or `None`; catches exceptions and returns `"error"` sentinel
- [x] 6.5 Implement `main()` coroutine — opens one shared session, calls both helpers, builds correlated results list
- [x] 6.6 Print formatted report: header + one row per issue (key, status, summary, Confluence match or "(no match)" / "(lookup error)")
- [x] 6.7 Handle empty Jira results: print "no issues found" and exit code 0

## 7. Documentation

- [x] 7.1 Add a "Python Examples" section to the top-level `README.md` covering: prerequisites (Python 3.10+, Node.js + `npx`), setup (`pip install -r requirements.txt` or `pip install -e .`), credential configuration (`.env` file), and individual run commands for each script
- [x] 7.2 Add inline comments to each Python file explaining MCP concepts, auth flow, and response parsing
