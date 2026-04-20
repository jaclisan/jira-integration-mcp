## Why

There is no proven end-to-end demonstration that an LLM-driven or script-based client can interact with real Atlassian services (Jira and Confluence) through an MCP server. This demo establishes that foundation by validating authentication, connectivity, and basic read operations against live Atlassian Cloud free-tier instances, giving teams a reproducible starting point for building MCP-powered Atlassian integrations.

## What Changes

- Add MCP server configuration for Atlassian credentials and tool definitions (Jira + Confluence)
- Add Jira read operations: query issues via JQL and retrieve key fields (key, summary, status, description)
- Add Confluence read operations: retrieve page content, title, body, and metadata from a given space
- Add a combined workflow that chains Jira and Confluence MCP tool calls into a single orchestrated flow
- Add usage examples (scripts/commands) for all operations
- Add documentation covering authentication flow, MCP tool exposure, and security notes

## Capabilities

### New Capabilities

- `mcp-server-config`: Environment variable configuration and tool definitions for the Atlassian MCP server (Jira and Confluence credentials, server startup)
- `jira-issue-query`: Read Jira issues using JQL, returning key, summary, status, and description via MCP
- `confluence-page-read`: Read Confluence page content (title, body, metadata) from a given space via MCP
- `combined-workflow`: Orchestrated flow that retrieves Jira issues and correlates or enriches them with Confluence content using MCP tool calls

### Modified Capabilities

<!-- No existing capabilities are being modified -->

## Impact

- No existing code is affected; this is a net-new demo project
- Requires valid Atlassian Cloud account (free tier) with API token credentials
- Depends on an existing Atlassian MCP server implementation (e.g., `@atlassian/mcp-server` or equivalent)
- All secrets must be supplied via environment variables; no credentials stored in source code
- Free-tier API rate limits apply (Jira: ~100 req/min, Confluence: ~100 req/min)
- Read-only by default; write operations (issue creation, page update) are optional and permission-gated
