## Context

The README has two separate areas to update:

1. **"Running the Examples"** — currently covers 5 read examples. The two new write scripts need to be added here as a clearly labelled optional subsection so users can find them.

2. **"Optional: Write Operations"** — currently shows raw inline `session.call_tool()` snippets with a note to "create a new script". Now that the scripts exist, this section should reference them directly with `python examples/...` commands.

## Goals / Non-Goals

**Goals:**
- Add write-examples subsection to "Running the Examples" with `python` commands and expected output
- Replace inline code snippets in "Optional: Write Operations" with `python examples/...` references
- Preserve the warning about real writes and the `pageId`/`projectKey` verification note

**Non-Goals:**
- Changing any Python source files
- Restructuring the README beyond these two sections
- Adding non-write examples or modifying existing read-example sections

## Decisions

### Decision: Add write examples as a subsection at the end of "Running the Examples"

Placed after "Combined Jira + Confluence workflow" under a "### Write operations (optional)" heading. This keeps read examples grouped first and makes write examples easy to skip. The warning is repeated inline so it's visible in context.

### Decision: "Optional: Write Operations" section becomes a pointer, not a code block

Replace the raw `session.call_tool()` snippets with `python examples/...` run commands. Keeps the section useful without duplicating content already in the scripts themselves.

## Risks / Trade-offs

- **Expected output for write scripts is non-deterministic** (returned `key` / `id` vary) → Mitigation: show representative JSON with a note that actual values will differ.
