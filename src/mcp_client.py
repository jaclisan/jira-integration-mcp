"""
mcp_client.py

Shared MCP client setup for the Atlassian demo examples.

Authentication:
  Set the following environment variables (or add them to a .env file next to
  this script):

    ATLASSIAN_BASE_URL   – e.g. https://yoursite.atlassian.net
    ATLASSIAN_EMAIL      – the email address of the Atlassian account
    ATLASSIAN_API_TOKEN  – an API token created at
                           https://id.atlassian.com/manage-profile/security/api-tokens

How MCP works here:
  The `mcp-atlassian` npm package (https://www.npmjs.com/package/mcp-atlassian)
  acts as the MCP server. This module spawns it as a subprocess and communicates
  via stdin/stdout using the MCP JSON-RPC wire protocol – exactly as the
  TypeScript examples do with StdioClientTransport.

Usage (in an async script):

    from mcp_client import create_atlassian_client

    async def main():
        async with create_atlassian_client() as session:
            result = await session.call_tool("search_jira_issues", {"jql": "..."})
"""

import os
import sys
from contextlib import asynccontextmanager
from typing import AsyncIterator

from dotenv import load_dotenv
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Load variables from a .env file in the project root.  load_dotenv() is a
# no-op when there is no .env file; real env vars always take precedence.
load_dotenv()

_REQUIRED_ENV_VARS = (
    "ATLASSIAN_BASE_URL",
    "ATLASSIAN_EMAIL",
    "ATLASSIAN_API_TOKEN",
)


def _validate_env() -> None:
    """Raise EnvironmentError if any required env var is missing."""
    missing = [key for key in _REQUIRED_ENV_VARS if not os.environ.get(key)]
    if missing:
        raise EnvironmentError(
            f"Missing required environment variable(s): {', '.join(missing)}\n"
            "Copy .env.example to .env and fill in your Atlassian credentials."
        )


@asynccontextmanager
async def create_atlassian_client(
    diagnostics: bool = False,
) -> AsyncIterator[ClientSession]:
    """Async context manager that yields a connected MCP ClientSession.

    Spawns `npx mcp-atlassian` as a subprocess (stdio transport) and performs
    the MCP initialization handshake.  The session is automatically closed when
    the `async with` block exits, even on errors.

    Args:
        diagnostics: When True, list all available MCP tools to stdout after
                     connecting.  Useful for debugging or first-run validation.

    Example::

        async with create_atlassian_client(diagnostics=True) as session:
            result = await session.call_tool("search_jira_issues", {"jql": "..."})
    """
    _validate_env()

    # Build the server parameters – mcp-atlassian reads credentials from the
    # environment variables we pass here.
    server_params = StdioServerParameters(
        command="npx",
        args=["mcp-atlassian"],
        env={
            **os.environ,  # inherit the full environment (PATH, etc.)
            "ATLASSIAN_BASE_URL": os.environ["ATLASSIAN_BASE_URL"],
            "ATLASSIAN_EMAIL": os.environ["ATLASSIAN_EMAIL"],
            "ATLASSIAN_API_TOKEN": os.environ["ATLASSIAN_API_TOKEN"],
            # Suppress mcp-atlassian's info/debug log lines from stdout so they
            # don't corrupt the JSON-RPC stdio channel.
            "LOG_LEVEL": "silent",
        },
    )

    # stdio_client is itself an async context manager that manages the
    # subprocess lifecycle and yields (read_stream, write_stream).
    async with stdio_client(server_params) as (read_stream, write_stream):
        # ClientSession wraps the streams and implements the MCP protocol.
        async with ClientSession(read_stream, write_stream) as session:
            # Perform the MCP initialization handshake.
            await session.initialize()

            if diagnostics:
                tools_result = await session.list_tools()
                print(
                    f"\n[MCP] Connected — {len(tools_result.tools)} tools available:"
                )
                for tool in tools_result.tools:
                    print(f"  • {tool.name}: {tool.description or ''}")
                print()

            yield session
