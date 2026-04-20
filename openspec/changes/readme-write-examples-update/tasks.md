## 1. Add write examples to "Running the Examples"

- [x] 1.1 After the "Combined Jira + Confluence workflow" subsection, add a "### Write operations (optional)" subsection with a warning note, `python examples/create_jira_issue.py` command, and representative expected output
- [x] 1.2 Add `python examples/update_confluence_page.py` command and representative expected output under the same subsection

## 2. Update "Optional: Write Operations" section

- [x] 2.1 Replace the "Create a Jira issue" inline code snippet block with a `python examples/create_jira_issue.py` run command and a note to edit `PROJECT_KEY` in the script
- [x] 2.2 Replace the "Update a Confluence page" inline code snippet block with a `python examples/update_confluence_page.py` run command and a note to edit `PAGE_ID` and `PAGE_VERSION` in the script

## 3. Verify

- [x] 3.1 Read the updated README sections and confirm both write scripts are documented with correct run commands, expected output, and warnings
