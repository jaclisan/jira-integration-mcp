## Context

The Atlassian ecosystem (Jira and Confluence) is ubiquitous in software teams. Atlassian Cloud exposes a well-documented REST API, and the MCP protocol enables LLM-driven clients to consume those APIs as structured tools without writing custom integration code per use case. An existing Atlassian MCP server (e.g., `@modelcontextprotocol/server-atlassian` or a community equivalent) already wraps Jira and Confluence REST APIs as MCP tools. This demo wires that server to real credentials and validates the full chain: credentials → MCP server → Atlassian Cloud → structured response.

**Current state:** No demo or reference implementation exists in this workspace. The MCP server package is an external dependency; we configure and invoke it rather than implement it.

**Constraints:**
- Atlassian Cloud free tier — rate limits apply, no custom apps, no OAuth app registration required for API token flow
- Credentials must never be committed to source control
- Read-only by default; write operations are opt-in and clearly marked

## Goals / Non-Goals

**Goals:**
- Prove end-to-end connectivity to Jira Cloud and Confluence Cloud via MCP
- Show authentication using Atlassian API Token + Email (Basic Auth over HTTPS)
- Provide runnable example scripts covering Jira JQL queries, Confluence page reads, and a combined cross-tool workflow
- Document the configuration, auth flow, and security model clearly

**Non-Goals:**
- Building or modifying the MCP server implementation itself
- Implementing a UI
- OAuth 2.0 (deferred — API token covers free-tier use cases and avoids OAuth app registration)
- Production hardening, persistence, or CI/CD pipeline integration
- Write operations beyond optional demonstrations

## Decisions

### D1: Use API Token + Email (Basic Auth) over OAuth 2.0

**Decision:** Authenticate via `Authorization: Basic base64(email:api_token)` with a personal Atlassian API token.

**Rationale:** OAuth 2.0 (3-legged) requires registering an Atlassian app in developer.atlassian.com, which adds setup friction for a demo. API tokens work immediately with a free-tier account and are the standard mechanism for server-to-server integrations. All Atlassian Cloud REST APIs support Basic Auth with an API token.

**Alternative considered:** OAuth 2.0 (client credentials / 3-legged). Rejected because it requires app registration, redirect URI handling, and token refresh logic — all unnecessary overhead for a local demo.

---

### D2: Use an existing community/official Atlassian MCP server package

**Decision:** Configure and run an existing MCP server (e.g., `@modelcontextprotocol/server-atlassian` or `mcp-atlassian`) rather than writing one from scratch.

**Rationale:** The goal is to validate the integration stack, not to implement an MCP server. Re-using an existing implementation keeps the demo minimal and focused on connectivity and usage patterns.

**Alternative considered:** Writing a custom MCP server in Node.js/Python. Rejected — out of scope per non-goals, and existing servers are already tested.

---

### D3: Environment variables for all secrets

**Decision:** All credentials (`ATLASSIAN_EMAIL`, `ATLASSIAN_API_TOKEN`, `JIRA_BASE_URL`, `CONFLUENCE_BASE_URL`) are supplied via environment variables or a `.env` file that is git-ignored.

**Rationale:** Prevents accidental credential commits. Follows 12-factor app conventions. Compatible with all MCP server configurations.

---

### D4: Example scripts in TypeScript/Node.js using the MCP SDK

**Decision:** Usage examples are written as TypeScript scripts using the `@modelcontextprotocol/sdk` client, invoked via `ts-node` or `npx tsx`.

**Rationale:** The MCP SDK is the canonical client library. TypeScript provides type safety and matches the ecosystem of most MCP server implementations. Scripts are self-contained and require no build step (`tsx` handles transpilation).

**Alternative considered:** Python with `mcp` package. Viable but creates a split-language project; TypeScript is preferred for ecosystem consistency.

---

### D5: Combined workflow as a standalone script

**Decision:** The cross-tool workflow (Jira + Confluence) is a single script that calls multiple MCP tools in sequence, not a long-running service.

**Rationale:** Keeps the demo simple and reproducible. No server process to manage beyond the MCP server itself (which the SDK can spawn as a subprocess).

## Risks / Trade-offs

- **[Risk] API token exposed in shell history** → Document use of `.env` file and `source .env` pattern; warn against inline credential passing
- **[Risk] Free-tier rate limits cause failures during rapid testing** → Add small delays between calls in example scripts; document limits in README
- **[Risk] MCP server package not actively maintained** → Pin to a specific version in `package.json`; document the chosen package and version
- **[Risk] Jira/Confluence schema changes break field parsing** → Use generic field access (`.fields.summary`, `.body.storage.value`) rather than brittle selectors; note this in docs
- **[Trade-off] API token vs. OAuth** → API tokens are per-user and can't be scoped narrowly; acceptable for a demo but not for production
- **[Trade-off] Read-only default** → Write operations are marked optional and skipped if permissions are absent; reduces risk of accidental data modification

## Migration Plan

1. Clone the repository
2. Copy `.env.example` to `.env` and fill in credentials
3. Run `npm install` to install MCP server and SDK dependencies
4. Run an example script: `npx tsx examples/jira-query.ts`
5. No rollback needed — no persistent state is written (read-only default)

## Open Questions

- **Which MCP server package?** Confirm the exact npm package name and version available for Atlassian (e.g., `mcp-atlassian` vs. `@modelcontextprotocol/server-atlassian`). The tasks will document the chosen package after validation.
- **Confluence space key:** Examples require a real space key from the user's instance — this will be a placeholder in scripts with a clear comment.
