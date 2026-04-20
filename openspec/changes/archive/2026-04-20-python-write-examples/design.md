## Context

All existing examples (`jira_query.py`, `confluence_list.py`, `confluence_read.py`, `combined_workflow.py`) use the same pattern:

```python
async with create_atlassian_client() as session:
    result = await session.call_tool("<tool_name>", {...})
    data = json.loads(result.content[0].text)
```

They also share the same exit-code pattern established across earlier fixes:
- `async def main() -> int`
- `return 0` / `return 1` inside the `async with` block
- `sys.exit(asyncio.run(main()))` at the entry point

The write examples must follow this exact pattern to stay consistent with the codebase.

## Goals / Non-Goals

**Goals:**
- Two minimal, self-contained scripts demonstrating real MCP write operations
- Consistent style with existing examples (no divergence in structure or exit pattern)
- Inline safety warning comment so users know writes are real
- Environment variables for all credentials (no hardcoded values)

**Non-Goals:**
- CLI argument parsing (inputs are hardcoded constants at the top of each script)
- Error handling beyond the existing examples' minimal level
- Integration with `combined_workflow.py` or any other script
- Unit tests

## Decisions

### Decision: Hardcoded constants at top of file, not CLI args

The request explicitly calls out "No CLI argument parsing." Inputs (`PROJECT_KEY`, `PAGE_ID`, etc.) are defined as uppercase constants at the top of the file — easy to edit, visually prominent, and consistent with how `_jql` / `_space_key` are set in other examples.

Alternative: `sys.argv` parsing — rejected per non-goals.

### Decision: `create_jira_issue.py` — use minimal required fields only

Fields: `projectKey`, `issueType`, `summary`, `description`, `priority`. These match the README's inline snippet and cover the tool's documented inputs. No optional fields added.

### Decision: `update_confluence_page.py` — document `version` as "current + 1"

The Confluence update API requires the caller to supply the new version number. A comment in the script will explain this is `current_version + 1` — the same note the README already uses.

### Decision: Print full JSON result, not formatted output

Write operations return a created/updated resource object. Printing `json.dumps(data, indent=2)` gives complete feedback without opinionated formatting — appropriate for an example script.

## Risks / Trade-offs

- **Real writes with hardcoded placeholder values** → Mitigation: top-of-file `# WARNING` comment; README already has a warning block. Values like `"DEMO"` and `"123456789"` are clearly placeholders.
- **`update_confluence_page` requires a valid `pageId`** → Mitigation: script comment instructs user to replace placeholder before running.
- **`version` must be exactly `current_version + 1`** → Mitigation: inline comment explains this; Confluence API returns a clear error if wrong.
