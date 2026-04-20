## Why

Two new runnable write-operation scripts were added (`examples/create_jira_issue.py` and `examples/update_confluence_page.py`) but the README's "Running the Examples" section still only documents the read examples. The "Optional: Write Operations" section still shows raw inline code snippets rather than pointing to the scripts. Users looking at the README have no way to discover or run the new write examples.

## What Changes

- Add a **"Write operations (optional)"** subsection under "Running the Examples" documenting how to run `create_jira_issue.py` and `update_confluence_page.py`, including expected output for each.
- Update the existing "Optional: Write Operations" section to reference the new scripts instead of showing raw inline code.

## Capabilities

### New Capabilities

- `readme-write-examples-section`: The README Running the Examples section SHALL document `create_jira_issue.py` and `update_confluence_page.py` with usage commands and expected output.

### Modified Capabilities

## Impact

- `README.md` only — no code changes.
