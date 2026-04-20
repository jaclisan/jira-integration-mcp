## Why

When `confluence_read.py` finds no page or encounters an error, it calls `sys.exit(1)` inside the `async with create_atlassian_client()` context manager. Because `anyio` wraps any exception raised inside a `TaskGroup` in a `BaseExceptionGroup`, the `SystemExit` is never cleanly propagated — instead Python prints a noisy multi-level traceback even though the error was already handled and reported to the user.

## What Changes

- `examples/confluence_read.py`: Replace `sys.exit(1)` calls inside `async with` with `return 1` pattern (same fix already applied to `jira_query.py`). Change `main()` return type from `None` to `int`, and call `sys.exit(asyncio.run(main()))` at entry point.
- Add `result.isError` check after each `call_tool` call so MCP-level errors (e.g. Confluence API errors) are reported cleanly instead of hitting JSON-parse fallbacks.

## Capabilities

### New Capabilities

- `confluence-read-clean-exit`: `confluence_read.py` exits cleanly (no ExceptionGroup traceback) when a page is not found, a tool call fails, or any other handled error occurs.

### Modified Capabilities

<!-- No existing spec-level capability requirements change -->

## Impact

- `examples/confluence_read.py` — logic change only; user-visible output is unchanged except the ExceptionGroup traceback is removed
- No changes to `src/mcp_client.py`, `package.json`, or any other file
- Same pattern already applied to `jira_query.py` — this brings `confluence_read.py` into alignment
