## Context

`README.md` was originally written when only TypeScript examples existed. A "Python Examples" section was later appended to the bottom during the `python-atlassian-examples` change, but the rest of the document was not updated. As a result, the README presents a split personality: the first ~280 lines describe a TypeScript-only project, and the last ~90 lines describe Python as an afterthought.

Sections that need updating:
- Architecture diagram (mentions only `example script (tsx)`)
- "What this demonstrates" bullets (no mention of Python)
- "Prerequisites" (Node.js-only)
- "Authentication Flow" narrative (references `createAtlassianClient` only)
- "Tool call pattern" (TypeScript-only code block)
- "Running the Examples" (all commands use `npx tsx`)
- Standalone "Python Examples" appendix (to be merged and removed)

## Goals / Non-Goals

**Goals:**
- Make Python and TypeScript feel equally prominent throughout the README
- Merge the Python appendix into existing sections so the document has a single linear flow
- Preserve all existing TypeScript content unchanged
- Keep the README concise — add Python variants, don't duplicate entire sections

**Non-Goals:**
- No changes to source code files
- No new examples beyond what is already implemented
- No restructuring of the overall README section order (beyond removing the appended Python section)
- No translation of the README to another language

## Decisions

### D1 — Side-by-side tabs/headings vs. merged prose
**Decision:** Use `#### TypeScript` / `#### Python` sub-headings inside each "Running the Examples" subsection to present both languages' commands clearly without duplicating prose.

**Rationale:** Keeps commands easy to find for each language without inflating the document length. Alternatives considered:
- Single unified code block: hard to distinguish languages at a glance
- Separate top-level sections: results in duplicate prose (setup, auth, etc.)

### D2 — Update architecture diagram to be language-agnostic
**Decision:** Replace `example script (tsx)` with `example script (TypeScript / Python)` in the ASCII art.

**Rationale:** The diagram communicates the overall flow, not the implementation language. A minor label change is the least-invasive fix.

### D3 — Remove the "Python Examples" appendix
**Decision:** Delete the standalone "## Python Examples" section after its content has been merged into the relevant upstream sections.

**Rationale:** Duplicate content creates maintenance burden and makes the document confusing. All Python-specific setup/run information will live alongside its TypeScript equivalent.

### D4 — Prerequisites: Python as optional
**Decision:** List Python 3.10+ under a "For Python examples" sub-bullet rather than as a top-level hard requirement.

**Rationale:** Python is not required to run the TypeScript examples. Marking it optional keeps the barrier-to-entry accurate for TypeScript-only users.

## Risks / Trade-offs

- **[Risk] Merge introduces merge conflicts if someone edits README in parallel** → Low risk; single-file change with no concurrent work expected.
- **[Trade-off] Side-by-side headings add vertical length** → Acceptable; the commands section grows but remains scannable.

## Migration Plan

1. Edit `README.md` in place: update diagram, prerequisites, auth flow, tool call pattern, running examples
2. Remove the "Python Examples" appendix block
3. No rollback needed — the change is purely additive/editorial to a documentation file
