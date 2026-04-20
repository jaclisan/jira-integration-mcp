## 1. Fix main() return type and entry point

- [x] 1.1 Change `async def main() -> None` to `async def main() -> int` in `examples/confluence_read.py`
- [x] 1.2 Replace `asyncio.run(main())` with `sys.exit(asyncio.run(main()))` in the `if __name__ == "__main__"` block
- [x] 1.3 Add `return 0` at the end of `main()` after the `async with` block (success path)

## 2. Replace sys.exit(1) calls inside async with

- [x] 2.1 Replace `sys.exit(1)` after the `search_confluence_pages` exception handler with `return 1`
- [x] 2.2 Replace `sys.exit(1)` in the "empty content → page not found" check (first occurrence) with `return 1`
- [x] 2.3 Replace `sys.exit(1)` in the "no page_id after JSON parse" check with `return 1`
- [x] 2.4 Replace `sys.exit(1)` after the `read_confluence_page` exception handler with `return 1`
- [x] 2.5 Change bare `return` statements (success early exits) to `return 0`

## 3. Add isError checks after call_tool

- [x] 3.1 After `search_confluence_pages` call_tool, add `if result.isError: print(error text to stderr); return 1`
- [x] 3.2 After `read_confluence_page` call_tool, add `if result.isError: print(error text to stderr); return 1`

## 4. Verify

- [x] 4.1 Run `python examples/confluence_read.py WIKI_DEMO "Getting Started"` — confirm clean error message with no traceback and exit code 1
- [x] 4.2 Run `python examples/confluence_read.py WIKI_DEMO "<valid page title>"` — confirm success output and exit code 0
