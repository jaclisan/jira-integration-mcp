## Context

The project currently has two parallel implementations in different directories:

| Layer | TypeScript (current) | Python (exists, to become canonical) |
|---|---|---|
| MCP client | `src/mcp-client.ts` | `examples/python/mcp_client.py` |
| Jira query | `examples/jira-query.ts` | `examples/python/jira_query.py` |
| Confluence list | `examples/confluence-list.ts` | `examples/python/confluence_list.py` |
| Confluence read | `examples/confluence-read.ts` | `examples/python/confluence_read.py` |
| Combined workflow | `examples/combined-workflow.ts` | `examples/python/combined_workflow.py` |
| Project config | `package.json` + `tsconfig.json` | `examples/python/pyproject.toml` + `requirements.txt` |

The Python files are already fully implemented and tested. The migration is primarily a file restructuring and cleanup, not a re-implementation. The MCP server (`mcp-atlassian`) remains an npm package spawned via `npx` — it is unaffected.

## Goals / Non-Goals

**Goals:**
- Establish Python as the sole canonical implementation language
- Promote `mcp_client.py` to `src/` to mirror the former `src/mcp-client.ts` position
- Promote example scripts to `examples/` (top-level, alongside where `.ts` files were)
- Promote `pyproject.toml` and `requirements.txt` to the project root
- Delete all TypeScript source files and TypeScript tooling config
- Produce a minimal `package.json` (or none) noting only the `npx mcp-atlassian` runtime requirement
- Update `README.md` to Python-only commands and project structure

**Non-Goals:**
- No changes to the Python implementation logic (already done)
- No changes to the MCP server or Atlassian API behaviour
- No new Python features or tests
- No Docker/CI pipeline changes

## Decisions

### D1 — Promote `mcp_client.py` to `src/`
**Decision:** Move `examples/python/mcp_client.py` → `src/mcp_client.py`. Update imports in all example scripts from `from mcp_client import ...` to `from src.mcp_client import ...` or use a root-relative import via `sys.path`.

**Rationale:** Mirrors the TypeScript project structure (`src/mcp-client.ts`), signals that `mcp_client.py` is a shared library module rather than a runnable example.

**Alternative — keep in `examples/`:** Simpler (no import path changes needed), but breaks the structural symmetry and makes `mcp_client.py` appear to be an example script.

**Resolution:** Keep the current `from mcp_client import` pattern by adding `sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))` at the top of each example, or use a `pyproject.toml` with a `src` package so `from mcp_client import` works from anywhere after `pip install -e .`.

### D2 — Root-level `pyproject.toml` replaces `package.json` as the project config
**Decision:** Promote `examples/python/pyproject.toml` to project root (updating package name/description). Keep a minimal top-level `package.json` only to document the `mcp-atlassian` npm runtime dependency so `npm install` / `npx mcp-atlassian` continues to work without a global install.

**Alternative — remove `package.json` entirely:** Cleaner Python-only project, but requires documenting the `npm install -g mcp-atlassian` prerequisite more prominently in the README.

**Resolution:** Keep a minimal `package.json` (`{ "dependencies": { "mcp-atlassian": "^2.1.0" } }`) so `npm install` still resolves `npx mcp-atlassian` via `node_modules/`. Remove all `scripts`, `devDependencies`, TypeScript-related fields.

### D3 — Import path for `mcp_client` in example scripts
**Decision:** Since `pyproject.toml` at the root declares a `src` layout and examples run with `python examples/<script>.py` from the project root, add `src/` as a package (with `__init__.py`) so examples import via `from mcp_client import create_atlassian_client` after `pip install -e .`, or inject `sys.path` for zero-install usage.

**Resolution:** Use `sys.path.insert` at the top of each example for maximum portability (no install required). Keep `pyproject.toml` for users who want `pip install -e .`.

### D4 — Delete `tsconfig.json`
**Decision:** Delete outright. No TypeScript files remain; the file has no value.

### D5 — README: Python-only, no side-by-side language tabs
**Decision:** Replace every `#### TypeScript` / `#### Python` double-section with a single Python command block. Update the architecture diagram, prerequisites (remove Node.js as a dev requirement, keep it as a runtime note for `npx mcp-atlassian`), and setup instructions.

## Risks / Trade-offs

- **[Risk] Developers who cloned the repo before this change will have stale TypeScript files** → Mitigation: README migration note; the deleted files will be absent from fresh clones.
- **[Trade-off] `sys.path` manipulation in example scripts is not idiomatic** → Acceptable for demo scripts; `pip install -e .` is the idiomatic path for library use.
- **[Risk] `npx mcp-atlassian` requires Node.js even in a Python project** → Mitigation: README prominently documents Node.js as a runtime prerequisite (not a dev prerequisite).

## Migration Plan

1. Move Python source files to their new paths
2. Update imports in example scripts
3. Promote `pyproject.toml` + `requirements.txt` to root, update metadata
4. Slim down `package.json` to runtime-only MCP server dependency
5. Delete TypeScript files and `tsconfig.json`
6. Update `README.md` to Python-only
7. Delete empty `examples/python/` directory
