## Context

The project contains four TypeScript demo examples that communicate with Atlassian Jira and Confluence through an MCP (Model Context Protocol) server via a stdio transport. A shared `src/mcp-client.ts` module handles client initialization, credential validation, and subprocess spawning. The examples are proof-of-concept scripts, not library code.

Python teams need equivalent scripts without a TypeScript/Node.js toolchain. The MCP Python SDK (`mcp`) is the official client library and provides a stdio transport that mirrors the TypeScript SDK's `StdioClientTransport`. No changes are required on the MCP server side; only client-side code changes.

Relevant constraints:
- MCP server is `mcp-atlassian` (npm package), spawned as a subprocess — same for both languages
- Credentials: `ATLASSIAN_BASE_URL`, `ATLASSIAN_EMAIL`, `ATLASSIAN_API_TOKEN` via environment variables
- Python 3.10+ required (match-statement syntax available, but not strictly needed here)
- All examples must be runnable standalone scripts

## Goals / Non-Goals

**Goals:**
- Provide Python equivalents of all four TypeScript examples with identical behavior
- Implement a shared Python MCP client setup module (`mcp_client.py`) analogous to `src/mcp-client.ts`
- Use the official `mcp` Python SDK for stdio transport and tool invocation
- Keep scripts self-contained, readable, and well-commented
- Add `pyproject.toml` (or `requirements.txt`) and a README section for running the Python examples

**Non-Goals:**
- No changes to the TypeScript examples or `src/` files
- No new Atlassian operations beyond what the TypeScript examples cover
- No async framework (FastAPI, etc.) or packaging as an installable library
- No test suite for the examples (they are demo scripts, not production code)
- No UI, CI pipeline changes, or Docker setup

## Decisions

### D1 — MCP Python SDK over a hand-rolled HTTP client
**Decision:** Use the `mcp` Python package (the official Python SDK) for transport and tool invocation.

**Rationale:** The TypeScript examples use `@modelcontextprotocol/sdk`; using the official Python counterpart maintains symmetry, reduces bespoke code, and stays current with the MCP spec. The SDK handles JSON-RPC framing, process lifecycle, and schema validation.

**Alternatives considered:**
- Hand-rolled subprocess + JSON-RPC: achievable, but fragile and higher maintenance
- `httpx` direct HTTP calls to Atlassian APIs: bypasses MCP entirely — violates the requirement

### D2 — `asyncio` with `async with` for client lifetime
**Decision:** Each example script is a top-level `asyncio` coroutine (`async def main`) using `async with mcp.ClientSession(transport)` for automatic connection teardown.

**Rationale:** The Python MCP SDK is async-native. Using `async with` ensures clean shutdown even on error, mirroring the TypeScript examples' `await client.close()` pattern.

**Alternatives considered:**
- Sync wrapper: the SDK does not expose a synchronous interface; adding one adds complexity
- Manual `try/finally` for teardown: more verbose; `async with` is idiomatic

### D3 — Shared `mcp_client.py` module in `examples/python/`
**Decision:** Place a `mcp_client.py` helper alongside the example scripts under `examples/python/`.

**Rationale:** Mirrors the existing `src/mcp-client.ts` structure. Keeps examples DRY while avoiding a formal package install step — scripts can do a plain `from mcp_client import create_atlassian_client`.

**Alternatives considered:**
- Inline client setup in each script: simpler but duplicates credential validation and transport config across four files
- A proper Python package under `src/`: over-engineered for demo scripts

### D4 — `python-dotenv` for `.env` loading
**Decision:** Load environment variables from `.env` via `python-dotenv` (matching the TypeScript `dotenv/config` import).

**Rationale:** Keeps the developer experience identical; the existing `.env.example` file works unchanged. `python-dotenv` is a lightweight, de-facto standard.

**Alternatives considered:**
- Manual `os.environ` only: requires the developer to export variables manually — worse DX

### D5 — `pyproject.toml` with optional `requirements.txt`
**Decision:** Add `examples/python/pyproject.toml` (PEP 518/621) to declare runtime dependencies (`mcp`, `python-dotenv`). Also emit a `requirements.txt` for teams that prefer pip-only workflows.

**Rationale:** `pyproject.toml` is the modern Python standard; `requirements.txt` is the lowest common denominator. Both together maximise compatibility without adding tooling.

## Risks / Trade-offs

- **[Risk] `mcp` Python SDK API surface may differ from TypeScript SDK** → Mitigation: verify tool invocation (`session.call_tool`) and response shape against the SDK source before coding each example; document any differences in inline comments.
- **[Risk] `mcp-atlassian` npm subprocess must be installed on the Python developer's machine** → Mitigation: README section explicitly states the Node.js/npm prerequisite and install command.
- **[Risk] Response JSON shapes from `mcp-atlassian` may vary** → Mitigation: use the same defensive parsing approach as the TypeScript examples (`.get()` with fallbacks, try/except around `json.loads`).
- **[Trade-off] Async-only scripts** → Some Python developers are unfamiliar with `asyncio.run()`; inline comments and the README explain the pattern.

## Migration Plan

1. Create `examples/python/` directory with `mcp_client.py`, four example scripts, `pyproject.toml`, and `requirements.txt`
2. Update the top-level `README.md` with a "Python Examples" section (setup + run commands)
3. No server changes, no TypeScript changes — zero migration risk for existing users

## Open Questions

- None — all technical decisions are resolved based on the existing TypeScript implementation and the MCP Python SDK documentation.
