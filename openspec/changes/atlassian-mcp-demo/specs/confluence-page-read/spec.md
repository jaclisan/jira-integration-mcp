## ADDED Requirements

### Requirement: Client can retrieve a Confluence page by space key and title
The system SHALL expose an MCP tool that accepts a Confluence space key and page title, and returns the page's `title`, `body` (in storage format), and metadata (`id`, `version`, `lastModified`).

#### Scenario: Page exists and is returned with full content
- **WHEN** the client calls the Confluence page read MCP tool with a valid space key and page title
- **THEN** the tool returns an object containing `id`, `title`, `version.number`, `lastModified`, and `body.storage.value`

#### Scenario: Page does not exist returns a not-found error
- **WHEN** the client calls the Confluence page read MCP tool with a valid space key but a title that does not exist
- **THEN** the tool returns a structured error indicating the page was not found

#### Scenario: Invalid space key returns a structured error
- **WHEN** the client calls the Confluence page read MCP tool with a space key that does not exist in the instance
- **THEN** the tool returns a structured error describing the invalid space

---

### Requirement: Client can list pages in a Confluence space
The system SHALL expose an MCP tool that accepts a Confluence space key and returns a list of pages in that space, each containing `id`, `title`, and `lastModified`.

#### Scenario: Space with pages returns a list
- **WHEN** the client calls the Confluence list pages MCP tool with a valid space key
- **THEN** the tool returns a list of pages where each entry contains `id`, `title`, and `lastModified`

#### Scenario: Empty space returns an empty list
- **WHEN** the client calls the Confluence list pages MCP tool with a valid space key that has no pages
- **THEN** the tool returns an empty list without error
