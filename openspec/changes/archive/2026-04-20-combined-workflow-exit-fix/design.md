## Context

`examples/combined_workflow.py` contains two bugs:

**Bug 1 — status field double-unpacking (line 145):**
```python
status = fields.get("status", {}).get("name", "Unknown")
```
The `mcp-atlassian` `searchJiraIssues` handler maps `issue.fields.status?.name` — so `fields.status` is already a plain string, not a nested dict. Calling `.get()` on a string raises `AttributeError`. This was the same bug fixed in `jira_query.py`.

**Bug 2 — `sys.exit(1)` inside `async with` (line 133):**
```python
async with create_atlassian_client() as session:
    ...
    sys.exit(1)  # raises SystemExit inside anyio TaskGroup → ExceptionGroup
```
Python's `anyio` library wraps any exception raised inside a `TaskGroup` in a `BaseExceptionGroup`. This was the same pattern fixed in both `jira_query.py` and `confluence_read.py`.

## Goals / Non-Goals

**Goals:**
- `combined_workflow.py` displays correct issue status strings in the report
- `combined_workflow.py` exits with code 1 and no traceback when Jira fetch fails
- `combined_workflow.py` exits with code 0 on success

**Non-Goals:**
- No changes to `fetch_jira_issues`, `find_confluence_page`, or report formatting logic
- No changes to any other file

## Decisions

### Fix status field: read directly as string
Replace `fields.get("status", {}).get("name", "Unknown")` with `fields.get("status", "Unknown")`. The handler already resolves the name; no nested dict access is needed.

### Fix entry point: return int from main()
Same pattern as `jira_query.py` and `confluence_read.py`:
- `async def main() -> int`
- All `sys.exit(1)` inside `async with` → `return 1`
- Bare `return` → `return 0`
- `return 0` at end of `main()`
- Entry: `sys.exit(asyncio.run(main()))`

## Risks / Trade-offs

None — both are one-line fixes with no behavioural side effects.
