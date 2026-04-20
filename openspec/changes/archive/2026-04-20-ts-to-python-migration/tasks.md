## 1. File Moves — Python sources to canonical paths

- [x] 1.1 Copy `examples/python/mcp_client.py` → `src/mcp_client.py`
- [x] 1.2 Create `src/__init__.py` (empty) so `src` is a Python package
- [x] 1.3 Copy `examples/python/jira_query.py` → `examples/jira_query.py`
- [x] 1.4 Copy `examples/python/confluence_list.py` → `examples/confluence_list.py`
- [x] 1.5 Copy `examples/python/confluence_read.py` → `examples/confluence_read.py`
- [x] 1.6 Copy `examples/python/combined_workflow.py` → `examples/combined_workflow.py`

## 2. Update imports in example scripts

- [x] 2.1 In `examples/jira_query.py` replace `from mcp_client import` with a `sys.path`-injected import pointing to `src/`
- [x] 2.2 In `examples/confluence_list.py` replace `from mcp_client import` with a `sys.path`-injected import pointing to `src/`
- [x] 2.3 In `examples/confluence_read.py` replace `from mcp_client import` with a `sys.path`-injected import pointing to `src/`
- [x] 2.4 In `examples/combined_workflow.py` replace `from mcp_client import` with a `sys.path`-injected import pointing to `src/`

## 3. Project configuration

- [x] 3.1 Copy `examples/python/pyproject.toml` → project root `pyproject.toml`; update `name`, `description`, and add `[tool.setuptools.packages.find]` to include `src`
- [x] 3.2 Copy `examples/python/requirements.txt` → project root `requirements.txt`
- [x] 3.3 Slim down root `package.json` to retain only `{ "dependencies": { "mcp-atlassian": "^2.1.0" } }` and remove all scripts, devDependencies, and TypeScript-related fields

## 4. Delete TypeScript files and config

- [x] 4.1 Delete `src/mcp-client.ts`
- [x] 4.2 Delete `examples/jira-query.ts`
- [x] 4.3 Delete `examples/confluence-list.ts`
- [x] 4.4 Delete `examples/confluence-read.ts`
- [x] 4.5 Delete `examples/combined-workflow.ts`
- [x] 4.6 Delete `tsconfig.json`

## 5. Clean up examples/python/

- [x] 5.1 Delete `examples/python/mcp_client.py`
- [x] 5.2 Delete `examples/python/jira_query.py`
- [x] 5.3 Delete `examples/python/confluence_list.py`
- [x] 5.4 Delete `examples/python/confluence_read.py`
- [x] 5.5 Delete `examples/python/combined_workflow.py`
- [x] 5.6 Delete `examples/python/pyproject.toml` and `examples/python/requirements.txt`
- [x] 5.7 Delete the now-empty `examples/python/` directory (or its `.gitkeep` if present)

## 6. Update README.md

- [x] 6.1 Update the architecture diagram to remove `(tsx)` reference; reflect Python as the sole client
- [x] 6.2 Update Prerequisites: Node.js 18+ remains for `npx mcp-atlassian` runtime; Python 3.10+ becomes a primary (not optional) prerequisite; remove TypeScript/npm as a dev requirement
- [x] 6.3 Update "Install dependencies" step: replace `npm install` with `pip install -r requirements.txt` (or `pip install -e .`); add a note that `npm install` is only needed to resolve `npx mcp-atlassian` locally
- [x] 6.4 Update "Authentication Flow" section: remove the TypeScript variant, keep only the Python variant
- [x] 6.5 Update the "Tool call pattern" section: remove the TypeScript code block, keep only the Python code block
- [x] 6.6 Update "Running the Examples": remove all `#### TypeScript` sub-headings; update run commands to `python examples/<script>.py` from the project root
- [x] 6.7 Update "Optional: Write Operations" section to show Python syntax instead of TypeScript
- [x] 6.8 Update the "What this demonstrates" intro to remove TypeScript-specific language
