## 1. Create create_jira_issue.py

- [x] 1.1 Create `examples/create_jira_issue.py` with module docstring, usage, and `# WARNING` comment about real writes
- [x] 1.2 Define top-of-file constants: `PROJECT_KEY`, `ISSUE_TYPE`, `SUMMARY`, `DESCRIPTION`, `PRIORITY`
- [x] 1.3 Implement `async def main() -> int` that calls `create_jira_issue` via `session.call_tool()`, parses the JSON result, and prints it with `json.dumps(..., indent=2)`
- [x] 1.4 Add `sys.exit(asyncio.run(main()))` entry point

## 2. Create update_confluence_page.py

- [x] 2.1 Create `examples/update_confluence_page.py` with module docstring, usage, and `# WARNING` comment about real writes (including note to verify `PAGE_ID`)
- [x] 2.2 Define top-of-file constants: `PAGE_ID`, `PAGE_TITLE`, `PAGE_CONTENT`, `PAGE_VERSION` (with inline comment: `current page version + 1`)
- [x] 2.3 Implement `async def main() -> int` that calls `update_confluence_page` via `session.call_tool()`, parses the JSON result, and prints it with `json.dumps(..., indent=2)`
- [x] 2.4 Add `sys.exit(asyncio.run(main()))` entry point

## 3. Verify

- [x] 3.1 Run `python examples/create_jira_issue.py` — confirm it starts, calls the tool, prints JSON output, and exits 0 (use a real project key from `.env`)
- [x] 3.2 Run `python examples/update_confluence_page.py` — confirm it exits cleanly (a 404 on an invalid page ID is acceptable; the goal is no ExceptionGroup traceback)
