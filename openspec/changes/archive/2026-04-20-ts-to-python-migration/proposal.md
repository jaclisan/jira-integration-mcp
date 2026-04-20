## Why

The project's runnable code is currently split across TypeScript (`src/`, `examples/*.ts`) and Python (`examples/python/`), requiring developers to maintain two implementations of identical logic. Since the Python examples are already complete and fully functional, migrating the project to Python as the single canonical language eliminates the duplication, removes the Node.js/TypeScript toolchain from the developer workflow, and makes the codebase accessible to Python-first teams without any loss of functionality.

## What Changes

- **BREAKING** Delete `src/mcp-client.ts` (replaced by `examples/python/mcp_client.py`, promoted to `src/mcp_client.py`)
- **BREAKING** Delete `examples/jira-query.ts`, `examples/confluence-list.ts`, `examples/confluence-read.ts`, `examples/combined-workflow.ts`
- **BREAKING** Delete `tsconfig.json`
- **BREAKING** Replace root `package.json` with a root-level `pyproject.toml` declaring Python dependencies; retain only a minimal `package.json` (or none) for documentation of the `npx mcp-atlassian` runtime requirement
- Move `examples/python/mcp_client.py` → `src/mcp_client.py` (mirrors the former `src/mcp-client.ts` position)
- Move `examples/python/jira_query.py`, `confluence_list.py`, `confluence_read.py`, `combined_workflow.py` → `examples/`
- Move `examples/python/pyproject.toml` and `examples/python/requirements.txt` → project root
- Delete the now-empty `examples/python/` directory
- Update `README.md` to reflect Python as the sole implementation language: remove all TypeScript command variants, update architecture diagram, prerequisites, setup instructions, and running commands

## Capabilities

### New Capabilities

<!-- All Python capabilities already exist in openspec/specs — no new capabilities introduced -->

### Modified Capabilities

- `python-mcp-client`: Module path changes from `examples/python/mcp_client.py` to `src/mcp_client.py`; import in example scripts updated accordingly
- `python-jira-query`: Script path changes from `examples/python/jira_query.py` to `examples/jira_query.py`; run command changes from `python jira_query.py` to `python examples/jira_query.py` (or equivalent from project root)
- `python-confluence-list`: Script path changes from `examples/python/confluence_list.py` to `examples/confluence_list.py`
- `python-confluence-read`: Script path changes from `examples/python/confluence_read.py` to `examples/confluence_read.py`
- `python-combined-workflow`: Script path changes from `examples/python/combined_workflow.py` to `examples/combined_workflow.py`

## Impact

- TypeScript toolchain (`typescript`, `tsx`, `@types/node`, `@modelcontextprotocol/sdk` npm package) no longer required at the project level
- `node_modules/` and `package-lock.json` can be removed from the project after migration
- `npx mcp-atlassian` still requires Node.js/npm on the developer machine at runtime (it is the MCP server subprocess)
- Python `mcp` and `python-dotenv` packages become root-level dependencies (in `pyproject.toml` / `requirements.txt`)
- All README TypeScript command variants (`npx tsx examples/...`) are replaced by Python variants
- `examples/python/` directory is deleted; scripts become first-class citizens under `examples/`
- No change to MCP server behaviour, Atlassian API surface, or environment variable requirements
