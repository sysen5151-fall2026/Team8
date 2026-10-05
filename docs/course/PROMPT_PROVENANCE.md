# GenAI prompt and provenance log

## Evidence boundaries

This records the current assistance session on 2026-10-05, not an invented historical transcript. Earlier development chats have not been supplied. Source Git commits describe implementation changes but do not prove the exact prompts, model settings or human reviews that produced them. Backfill earlier entries only from real retained records.

## Current session record

| Field | Record |
|---|---|
| Human request | Import JobHunterAgent into SYSEN5151_Team8 and organize course evidence: contextual structure, OpsCon/external inventory, walking skeleton, function-to-need requirements, GenAI provenance and constrained generation. |
| Supplied evidence | Two images: primary use-case actions/participants; Milestone 1 review checklist. |
| AI tool | Codex desktop assistant; precise underlying model/version not independently established in this record. |
| Inputs inspected | Source README, custom handlers/state/policy/loop/repository, API routes/schemas, UI material actions, existing tests and repository layout. |
| Outputs | Course README, context, derived SPEC, demo/capture instructions, provenance examples, milestone checklist, validation record and local import package. |
| Change scope | Documentation and copied source images; existing runtime retained. No new production workflow generated. |
| Human review | Pending team review, requirement-baseline reconciliation and course-format confirmation. |
| Missing evidence | Approved needs/requirements and OpsCon; historical chats; actual live UI captures; destination repository access. |

## Presentation-ready consolidated prompt (reconstructed example)

This is a retrospective summary of the current request, not a verbatim historical development prompt and not proof that the original project was generated under these constraints.

> Inspect the existing JobHunterAgent implementation and the supplied UC.1.1–UC.1.8 diagram. Prepare Milestone 1 documentation without replacing the application. Map each existing function to stakeholder needs, requirement text, source files and acceptance evidence. Preserve user-controlled inputs, evidence-grounded claims, verification, explicit human approval and SQLite persistence. Mark derived need/requirement IDs and missing approvals. Document one resume-to-approved-result path, its model stubs and real UI capture requirements. Record source commit, changes, checks and human-review status. Do not invent approvals, prior chats, live screenshots or successful tests.

## Bounded code-generation example A — SR-02 / UC.1.3

**Example only; not executed in this documentation session.**

```text
Read SPEC.md SR-02 and custom_agent/handlers.py::_validate_evidence.
Task: fix only a demonstrated non-verbatim evidence validation defect.
Input: supplied resume text and extracted ResumeEvidence.exact_text.
Output: valid existing state, or a controlled error when any quote is absent.
Allowed scope: the validator and its focused regression test.
Acceptance: valid quotations pass; an invented quotation is rejected before
matching/drafting; existing error and state contracts are preserved.
Non-goals: changing the model provider, scoring, UI or entire project.
First identify the failing case; propose the minimal diff; run the focused test.
Record actual prompt, model metadata if available, diff, tests and reviewer decision.
```

## Bounded code-generation example B — SR-03 / UC.1.8

**Example only; not executed in this documentation session.**

```text
Read SPEC.md SR-03 and custom_agent/policy.py.
Task: fix only an observed approval-transition defect.
Contract: only a currently reviewable, verified draft may become approved;
rejection requires feedback and routes through revision and verification.
Allowed files: custom_agent/policy.py and the affected lifecycle tests.
Acceptance: failed verification cannot approve; duplicate/stale reviews fail;
rejection returns to awaiting_review after verification.
Preserve schemas, persistence boundaries and frozen LangGraph code.
Do not generate new unrelated features or an entire replacement application.
```

## Required log fields for each future assisted change

Date; author; requirement/action IDs; exact prompt; model/version when known; files/context supplied; resulting diff/commit; actual checks and results; human disposition; residual limitations. Never claim a reconstructed example was the original prompt. Confirm any course-mandated provenance template before final submission.

Source implementation SHA: `b263727ddf51d3ab2ecff45c80fc598210c96baa`. Runtime source was copied without changes. Python 3.9 dependency installation could not satisfy the source requirements; validation uses Python 3.12, matching source CI. See VALIDATION.md for observed results.

## Follow-up session — report reconciliation and local handoff

Human supplied the two team PDFs and requested reading, then authorized local VS Code preparation and manual push. AI extracted report text, inspected system context and traceability figures, replaced derived IDs with report ST/SN/SR identifiers, retained source PDFs and documented evidence limits. No production code generated. No remote push performed.

Actual task scope (summary, not verbatim transcript): prepare existing project locally for VS Code, reconcile course documentation with the supplied report baseline, and leave publication to the user. Preserve the fourteen report requirement statements, distinguish operational and project-governance requirements, and flag insufficient SR-08 → X.F.4 evidence.

Prior provenance entries stating reports were missing describe the earlier session, before PDFs were supplied. They are preserved as historical context; the current source baseline is documented in SPEC. Instructor approval and historical developer prompts remain unverified.

## Destination correction

The user corrected the destination to `sysen5151-fall2026/Team8`. Earlier `lanlanZ7/SYSEN5151_Team8` entries describe the original destination and successful user push to that personal repository. The local origin now points to the course repository; previous-target retains the earlier remote. Course destination publication remains pending user Git authentication and push.


## Follow-up: live UI screenshots and bounded fix — 2026-10-05

User request: run the existing version and fill the required screenshots. Operated an isolated local demo using the existing application, synthetic data and configured real model. Captured inputs, fit/evidence, draft verification, explicit resume-item approval and recovery after process restart. Stored original screenshots, synthetic fixtures, API evidence and an index in evidence/ui; linked them into SPEC, walking skeleton, checklist and presentation notes.

Actual scoped implementation instruction used for the discovered defect: preserve the existing job/evidence input behavior under SR-01/SR-03; capture the submitted form before asynchronous requests so successful saves can reset the form and refresh the UI; update the script cache version. Limit changes to the affected submit handlers and asset reference. Preserve validation and existing endpoints. Verify the real save flow and existing frontend/helper checks. This records the current bounded change, not a reconstruction of historical code-generation prompts.

Changed web_app/app.js and web_app/index.html. Existing Python frontend checks: 6 passed; JS helper checks: 18 passed. Captures use a live configured model, not stubs. Resume approved at item version 6; entire pack is not approved. No credentials or private original database records included. Remaining presentation/requirement acceptance decisions belong to the team. No remote push performed by this follow-up.
