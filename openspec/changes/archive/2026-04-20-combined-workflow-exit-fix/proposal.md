## Why

`combined_workflow.py` has two bugs that together cause an `ExceptionGroup` traceback when run:

1. **`status` field double-unpacking**: `fields.get("status", {}).get("name", "Unknown")` — the `mcp-atlassian` handler already resolves `status` to a plain string, so calling `.get()` on it raises `AttributeError: 'str' object has no attribute 'get'`.
2. **`sys.exit(1)` inside `async with`**: Calling `sys.exit(1)` inside an `anyio` `TaskGroup` context causes `SystemExit` to be wrapped in a `BaseExceptionGroup`, producing a verbose multi-level traceback even when the error was already handled.

Both bugs follow identical patterns already diagnosed and fixed in `jira_query.py` and `confluence_read.py`.

## What Changes

- `examples/combined_workflow.py`:
  - Fix `fields.get("status", {}).get("name", "Unknown")` → `fields.get("status", "Unknown")`
  - Change `async def main() -> None` to `async def main() -> int`
  - Replace `sys.exit(1)` call inside `async with` with `return 1`
  - Replace bare `return` (early success exit) with `return 0`
  - Change entry point to `sys.exit(asyncio.run(main()))`
  - Add `return 0` at end of `main()` after the `async with` block

## Capabilities

### New Capabilities

- `combined-workflow-clean-exit`: `combined_workflow.py` exits cleanly (no ExceptionGroup traceback) when errors occur, and exits with code 0 on success.

### Modified Capabilities

<!-- No existing spec-level capability requirements change -->

## Impact

- `examples/combined_workflow.py` — logic change only; user-visible output is unchanged except the ExceptionGroup traceback and AttributeError are removed
- No changes to any other file
