# Primary walking skeleton and evidence capture

## End-to-end path

User-controlled resume + posting → real custom handlers → requirement/evidence matching → grounded draft → verification → durable awaiting_review → explicit human approval → persisted approved state.

Use the existing custom runtime. Model responses may be scripted; HTTP, workflow, state transitions and SQLite must be identified separately from the model stub. The existing scripted-handler and scripted-model tests exercise different depths of the path:

```bash
python -m pytest -q tests/test_custom_agent.py tests/test_api.py tests/test_application_pack.py
```

- `test_real_step_handler_completes_happy_path_with_fake_model`: real computation handlers and normalization, scripted structured model outputs, temporary SQLite; stops at review.
- `test_complete_happy_path_pauses_then_approves`: workflow through persisted explicit approval with a stub computation handler.
- `test_pause_reject_revise_verify_and_pause_again`: rejection/revision branch.
- `test_new_repository_instance_recovers_awaiting_review`: reopens SQLite then approves.

These tests complement each other; they must not be presented as one live UI/full-stack execution. Validation results are in `VALIDATION.md`.

## Actual UI implementation path

Materials uses `api/pack_routes.py` and `agent_runtime/application_pack/`, rather than invoking the `/runs` custom loop directly. `test_pack_resume_cover_question_and_approval`, `test_pack_api_and_safe_chrome_rendering` and `test_integrated_pack_review_survives_database_restart` cover that workflow with fake model outputs. This is the route to pair with UI screenshots; custom-loop tests establish the narrower modeled resume behavior.

## Wednesday live UI demonstration

1. Start the local API using README instructions and a team-approved model service.
2. Open `/app`; in Settings upload an anonymized selectable-text PDF.
3. Save a public job and verify its description/source. Show user-editable input (UC.1.1/X.F.1/X.F.2/X.F.5).
4. Select Analyze fit; show requirement groups, evidence and gaps (UC.1.2–UC.1.4).
5. In Materials create an Application Pack, then select Generate tailored resume. Open the draft and show its Verified/Review available badge. For detailed claim/evidence and verification JSON, use the pack-detail endpoint in `/docs` (UC.1.5–UC.1.7). Analyze fit alone does not cover drafting/verification/review.
6. Review the evidence, select Approve, and reopen the application to show persisted state (UC.1.8/X.F.4).
7. If UI approval or generation fails, show the failure accurately and the offline workflow evidence; do not mark live success.

## Submission screenshot evidence — captured 2026-10-05

The real UI path ran with a live configured model and an isolated SQLite demo database. See [screenshot gallery and capture manifest](evidence/ui/README.md) for inputs, requirement/evidence matching, verified draft, explicit resume approval, and state recovered after an actual process restart. All input data is synthetic.

| File | Observed result | Trace |
|---|---|---|
| [01-inputs.jpg](evidence/ui/01-inputs.jpg) | User-controlled target posting; uploaded resume shown in 00-resume.jpg | UC.1.1 |
| [02-match.jpg](evidence/ui/02-match.jpg) | Match explanation and confirmation needs; original evidence in 02c-career-evidence.jpg | UC.1.2–1.4 |
| [03-draft-verification.jpg](evidence/ui/03-draft-verification.jpg) | Tailored resume Verified and awaiting review | UC.1.5–1.7 |
| [04-approved.jpg](evidence/ui/04-approved.jpg) | Resume item Approved, version 6 | UC.1.8 |
| [05-reopened.jpg](evidence/ui/05-reopened.jpg) | Same item Approved, version 6 after server restart | X.F.4 |

The resume item is approved; the whole pack remains awaiting_review because the cover letter is not generated. No submission occurred. The live path uses Materials/application-pack code, not the custom `/runs` loop. UI displayed persisted approval after reopening Materials; see VALIDATION for observed limitations.

## Report baseline alignment

Primary mission scenario is Mission report section 3.2.5, Approve a Tailored Resume. The original section 3.2.9 describes an all-stub initial skeleton; current source is a later implementation increment. For the demo, trace personalized output to SR-01, evidence/uncertainty to SR-02 and all user decisions to SR-03. Live screenshot evidence is linked above. Report source PDFs are retained in evidence/.
