# Validation record — 2026-10-05

Source baseline: `b263727ddf51d3ab2ecff45c80fc598210c96baa`.
Changes: documentation and supplied source images only; no runtime changes.
Environment: macOS, Python 3.12.14, dependencies installed from repository `requirements.txt`; bundled Node runtime.

## Observed checks

```text
python -m pytest -q tests/test_custom_agent.py tests/test_api.py tests/test_application_pack.py
81 passed in 16.49s

node --test tests/test_copilot_ui.mjs tests/test_learning_ui.mjs tests/test_mock_interview_ui.mjs
18 passed, 0 failed
```

Python checks cover input rejection, grounded evidence, custom handlers, workflow transitions, failed-verification approval blocks, revision, API contracts, application-pack generation/review and SQLite recovery. Model behavior is fake/scripted. Browser-side tests check rendering and UI helpers; they are not a live browser demonstration.

Full Python suite was not rerun for this documentation-only change. The old README's 638-pass count is historical, not this session's result. No real-model evaluation or paid provider request was made. No live UI screenshots were captured.

Raw current-session outputs are retained as `evidence/validation-python.txt` and `evidence/validation-ui.txt`.

## Repository transfer status

Source clone succeeded. Destination GitHub connector returned 404 twice; anonymous Git access requires credentials. No destination branch was modified and no successful remote push is claimed. Local source history is retained; migration must preserve any existing destination files/history after access is granted.

## Report reconciliation follow-up

Report PDFs and documentation were added after the checks above. Runtime source remains unchanged. Documentation links and Git diff whitespace were checked; runtime tests were not repeated. User chose local VS Code handoff and manual push.
