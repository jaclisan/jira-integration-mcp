## ADDED Requirements

### Requirement: Correct status display in combined workflow report
`combined_workflow.py` SHALL display the correct Jira issue status string in the report. The status value returned by `search_jira_issues` is a plain string and SHALL be used directly without nested dict access.

#### Scenario: Status field is a plain string
- **WHEN** `search_jira_issues` returns an issue with `fields.status = "In Progress"`
- **THEN** the report row shows `In Progress` in the STATUS column

#### Scenario: Status field is absent
- **WHEN** `search_jira_issues` returns an issue with no `status` field
- **THEN** the report row shows `Unknown` in the STATUS column

### Requirement: Clean exit on Jira fetch error
`combined_workflow.py` SHALL exit with code 1 and a human-readable error message to stderr when fetching Jira issues fails, without printing a Python traceback.

#### Scenario: Jira fetch raises an exception
- **WHEN** `fetch_jira_issues` raises an exception inside the `async with` block
- **THEN** the script prints the error to stderr and exits with code 1 without any ExceptionGroup traceback

### Requirement: Clean exit on success
`combined_workflow.py` SHALL exit with code 0 after successfully printing the correlated report.

#### Scenario: Report printed successfully
- **WHEN** the correlated report is fully printed
- **THEN** the script exits with code 0
