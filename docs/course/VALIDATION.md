# Validation record — 2026-10-05

Source baseline: `b263727ddf51d3ab2ecff45c80fc598210c96baa`.
Initial checks below preceded the later live UI run and scoped runtime fix.
Environment: macOS, Python 3.12.14, dependencies installed from repository `requirements.txt`; bundled Node runtime.

## Observed checks

```text
python -m pytest -q tests/test_custom_agent.py tests/test_api.py tests/test_application_pack.py
81 passed in 16.49s

node --test tests/test_copilot_ui.mjs tests/test_learning_ui.mjs tests/test_mock_interview_ui.mjs
18 passed, 0 failed
```

Python checks cover input rejection, grounded evidence, custom handlers, workflow transitions, failed-verification approval blocks, revision, API contracts, application-pack generation/review and SQLite recovery. Model behavior is fake/scripted. Browser-side tests check rendering and UI helpers; they are not a live browser demonstration.

Full Python suite was not rerun for this documentation-only change. The old README's 638-pass count is historical, not this session's result. At that earlier check stage no real-model request or live screenshots were made. The later execution below supersedes that status.

Raw current-session outputs are retained as `evidence/validation-python.txt` and `evidence/validation-ui.txt`.

## Repository transfer status

Source clone succeeded. Destination GitHub connector returned 404 twice; anonymous Git access requires credentials. No destination branch was modified and no successful remote push is claimed. Local source history is retained; migration must preserve any existing destination files/history after access is granted.

## Report reconciliation follow-up

Report PDFs and documentation were added after the checks above. Runtime source remains unchanged. Documentation links and Git diff whitespace were checked; runtime tests were not repeated. User chose local VS Code handoff and manual push.


## Real UI execution and form fix — 2026-10-05

Ran the current repository at port 8001 with an isolated SQLite database, synthetic resume/posting and the locally configured real model `gemini-3.7-flash` (provider host `generativelanguage.googleapis.com`). Browser actions uploaded a resume, saved a posting, analyzed fit, generated a tailored resume, reviewed and approved it. After stopping and restarting the server, the same item remained Approved at version 6. Screenshot and API evidence, run IDs and timestamps: [capture manifest](evidence/ui/README.md).

Observed fit: 89%; missing Kubernetes evidence and work-authorization confirmation remained visible. Draft generation revised content before verification passed. Item approval succeeded; the full application pack remains awaiting_review because its required cover letter is not generated. No application was sent. Approval persistence preceded immediate UI refresh, so reopening Materials displayed the result; this remains a UI responsiveness limitation.

The save-job handler used event.currentTarget after awaiting a request, causing a null reset error after the database save. Captured the form before awaiting in job/evidence submit handlers and bumped the JavaScript asset version. Saving/reopening the same synthetic role then displayed the normal success state. Existing checks after the fix:

```text
python -m pytest -q tests/test_web_frontend.py
6 passed in 1.33s
node --test tests/test_copilot_ui.mjs tests/test_learning_ui.mjs tests/test_mock_interview_ui.mjs
18 passed, 0 failed
```

This is one observed real-model example, not a model-quality benchmark or full stakeholder acceptance. Full Python suite was not rerun. Exported resume PDF was rendered and visually inspected. User's original running database was not used for demo writes. Final publication remains the user's manual push to sysen5151-fall2026/Team8.
