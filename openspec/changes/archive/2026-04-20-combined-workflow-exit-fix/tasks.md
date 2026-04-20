## 1. Fix status field access

- [x] 1.1 In `fetch_jira_issues` result processing or in `main()`, replace `fields.get("status", {}).get("name", "Unknown")` with `fields.get("status", "Unknown")`

## 2. Fix main() return type and entry point

- [x] 2.1 Change `async def main() -> None` to `async def main() -> int`
- [x] 2.2 Replace `sys.exit(1)` inside the `async with` block with `return 1`
- [x] 2.3 Replace bare `return` (early success exit — "No issues found") with `return 0`
- [x] 2.4 Add `return 0` at the end of `main()` after the `async with` block
- [x] 2.5 Replace `asyncio.run(main())` at entry point with `sys.exit(asyncio.run(main()))`

## 3. Verify

- [x] 3.1 Run `python examples/combined_workflow.py` — confirm report prints with correct status values and no ExceptionGroup traceback, exit code 0
