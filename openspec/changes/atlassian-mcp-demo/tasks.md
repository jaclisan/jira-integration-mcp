## 1. Project Scaffolding

- [x] 1.1 Initialize `package.json` with name `atlassian-mcp-demo`, set `type: "module"`, and add dev dependencies: `typescript`, `tsx`, `@types/node`
- [x] 1.2 Add runtime dependency for the Atlassian MCP server package (e.g., `mcp-atlassian` or equivalent; confirm exact package name)
- [x] 1.3 Add runtime dependency `@modelcontextprotocol/sdk` for the MCP client
- [x] 1.4 Create `tsconfig.json` targeting ES2022 with `moduleResolution: bundler` and `strict: true`
- [x] 1.5 Create `.env.example` with all required variables: `ATLASSIAN_EMAIL`, `ATLASSIAN_API_TOKEN`, `JIRA_BASE_URL`, `CONFLUENCE_BASE_URL`, and an optional `JIRA_PROJECT_KEY` and `CONFLUENCE_SPACE_KEY`
- [x] 1.6 Add `.env` to `.gitignore` (create `.gitignore` if absent)
- [x] 1.7 Create `examples/` directory with a `.gitkeep` placeholder

## 2. MCP Server Configuration

- [x] 2.1 Create `src/mcp-client.ts` that reads all required env vars on startup and throws a descriptive error naming any missing variable
- [x] 2.2 In `src/mcp-client.ts`, implement a `createAtlassianClient()` factory that spawns the Atlassian MCP server as a stdio subprocess using `StdioClientTransport` from the MCP SDK
- [x] 2.3 Verify the client connects successfully and lists available tools; log tool names to stdout for diagnostic purposes
- [x] 2.4 Add a `README.md` section "Environment Setup" documenting each env var, where to generate an Atlassian API token, and how to run the examples

## 3. Jira Issue Query Example

- [x] 3.1 Create `examples/jira-query.ts` that imports `createAtlassianClient()` and accepts a JQL query from `process.argv[2]` (with a sensible default)
- [x] 3.2 Call the Jira MCP tool with the JQL string and a `maxResults` of 10
- [x] 3.3 Print each returned issue's `key`, `summary`, `status`, and `description` (truncated to 200 chars) to stdout in a readable format
- [x] 3.4 Handle and print structured errors (invalid JQL, auth failure) without stack traces

## 4. Confluence Page Read Example

- [x] 4.1 Create `examples/confluence-list.ts` that imports `createAtlassianClient()` and accepts a space key from `process.argv[2]` (with a sensible default from env)
- [x] 4.2 Call the Confluence list-pages MCP tool and print each page's `id`, `title`, and `lastModified`
- [x] 4.3 Create `examples/confluence-read.ts` that accepts a space key and page title from `process.argv`, calls the Confluence page read MCP tool, and prints `title`, `version`, `lastModified`, and the first 500 chars of `body.storage.value`
- [x] 4.4 Handle not-found and invalid-space errors gracefully

## 5. Combined Workflow

- [x] 5.1 Create `examples/combined-workflow.ts` that accepts a JQL string (argv[2]) and a Confluence space key (argv[3])
- [x] 5.2 Query Jira issues via MCP tool and collect their summaries
- [x] 5.3 For each Jira issue summary, attempt to retrieve a matching Confluence page by title via MCP tool; collect hits and misses
- [x] 5.4 Print a combined report: Jira issues with a "confluence_match" field showing matched page title and id, or `null` if no match
- [x] 5.5 Ensure all Atlassian data access in this script goes through MCP `callTool()` — no direct HTTP calls

## 6. Documentation

- [x] 6.1 Write `README.md` introduction: what the demo proves, architecture diagram (text), and prerequisites
- [x] 6.2 Document the authentication flow: how API token + email maps to HTTP Basic Auth, how the MCP server uses it, and security notes (token scope, rotation)
- [x] 6.3 Document how the MCP server exposes Atlassian capabilities: tool names, input schemas, and output shapes for the tools used in examples
- [x] 6.4 Add a "Running the Examples" section with exact commands for each script and expected output
- [x] 6.5 Add an "Assumptions & Limitations" section covering free-tier rate limits, read-only default, and optional write operations
- [x] 6.6 Add an "Optional: Write Operations" section documenting how to enable and run Jira issue creation and/or Confluence page update examples (clearly marked as opt-in)
