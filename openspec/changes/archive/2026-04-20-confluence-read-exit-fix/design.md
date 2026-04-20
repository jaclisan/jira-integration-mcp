## Context

`examples/confluence_read.py` uses `sys.exit(1)` in multiple error paths inside an `async with create_atlassian_client()` block. Python's `anyio` library (used by the MCP SDK's `stdio_client`) wraps any exception raised inside a `TaskGroup` in a `BaseExceptionGroup`. This means `SystemExit` is not propagated cleanly — Python prints a verbose multi-level traceback, even though the script already printed a clear user-facing error message.

The identical issue was already diagnosed and fixed in `examples/jira_query.py` in the same session.

Current problematic pattern:
```python
async def main() -> None:
    async with create_atlassian_client() as session:
        ...
        sys.exit(1)           # ← raises SystemExit inside TaskGroup → ExceptionGroup

if __name__ == "__main__":
    asyncio.run(main())
```

## Goals / Non-Goals

**Goals:**
- `confluence_read.py` exits with code 1 and no traceback when a page is not found
- `confluence_read.py` exits with code 1 and no traceback when any handled error occurs
- `confluence_read.py` exits with code 0 on success
- `result.isError` is checked after each `call_tool` to surface MCP-level errors cleanly

**Non-Goals:**
- No changes to `src/mcp_client.py` or the MCP client logic
- No changes to error message text (user-visible output stays the same)
- No fix for other example scripts (they either already use the correct pattern or will be fixed separately)

## Decisions

### Return int from `main()` instead of calling `sys.exit()` inside async context

Replace all `sys.exit(1)` / `return` inside `main()` with `return 1` / `return 0`. Call `sys.exit(asyncio.run(main()))` at the module entry point so the exit code is applied after `anyio` has fully torn down the task group.

**Alternative considered:** Wrap the `async with` in a `try/except BaseExceptionGroup` — rejected because it's defensive complexity around a pattern that simply shouldn't be used.

**Alternative considered:** Use `os._exit(1)` which bypasses `anyio` cleanup — rejected because it skips atexit handlers and is unsafe.

### Add `result.isError` checks

After each `call_tool`, check `result.isError` before attempting to parse `result.content[0].text` as JSON. This matches the pattern in `jira_query.py` and gives a cleaner error message than falling through to the JSON-parse exception handler.

## Risks / Trade-offs

- `return 0` at the end of `main()` after the `async with` block is essential — if the `async with` exits normally (no error), the function must return 0, not `None` (which `sys.exit` treats as 0, but the type annotation should be correct).
- No migration risk — this is a local script with no dependents.

## Open Questions

None — the fix pattern is well-established by the `jira_query.py` precedent.
