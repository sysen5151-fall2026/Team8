# Milestone 1 specification and model-to-product traceability

Status: **working derived specification — approval pending**. UC/X.F. identifiers are transcribed from the supplied diagram. N-D*/R-D* are newly assigned derived IDs, not the team's approved requirement IDs. The existing code predates this specification; this file maps it retrospectively and constrains future changes. Approval owner/date and links to the authoritative OpsCon and requirement baseline: **pending**.

## Stakeholders and derived needs

| Derived need | Stakeholder | Need | Source/status |
|---|---|---|---|
| N-D01 | Job seeker | Control inputs and decide whether to accept generated materials | Derived from X.F.1, X.F.5, UC.1.7/1.8 |
| N-D02 | Job seeker | Understand job fit and obtain relevant tailored content | Derived from UC.1.2/1.4/1.5 |
| N-D03 | Job seeker; recipient/recruiter (inferred stakeholder) | Trust that resume claims reflect actual candidate evidence | Derived from UC.1.3/1.6; recruiter absent from diagram |
| N-D04 | Job seeker; maintainer (inferred stakeholder) | Resume work and inspect decisions/results reliably | Derived from X.F.4 and approval flow |

Course reviewer is an evidence audience, not automatically an operational stakeholder. Replace or align these derived entries with approved integrated needs before declaring the baseline complete.

## Requirements

| ID | Requirement (the system shall…) | Need |
|---|---|---|
| R-D01 | Accept user-supplied resume text and job description and reject either when blank. | N-D01 |
| R-D02 | Structure the supplied posting into identified requirements before matching. | N-D02 |
| R-D03 | Identify resume evidence and reject extracted evidence quotations absent from the supplied resume. | N-D03 |
| R-D04 | Associate identified job requirements with source-supported resume evidence and identify gaps. | N-D02, N-D03 |
| R-D05 | Generate a tailored draft whose claims reference resume evidence and source entries. | N-D02, N-D03 |
| R-D06 | Check generated claim references and structure, expose verification failures, and prevent approval of a failed-verification draft. | N-D03 |
| R-D07 | Pause and present the draft and verification result for user review without automatic approval. | N-D01, N-D04 |
| R-D08 | Persist explicit approval or accept rejection feedback and return the revised draft through verification to review. | N-D01, N-D04 |
| R-D09 | Persist workflow state and events in SQLite and recover a pending review after reopening the database. | N-D04 |

## Function → need → requirement → implementation → acceptance evidence

| Action | Function | Needs | Requirements | Implementation | Acceptance criterion | Evidence target |
|---|---|---|---|---|---|---|
| UC.1.1 | Receive User-Controlled Inputs | N-D01 | R-D01 | `api/schemas/runs.py`; `custom_agent/handlers.py::_validate_input` | Reject blank resume/JD; retain supplied values | `tests/test_api.py::test_create_run_rejects_empty_resume_or_job_description` |
| UC.1.2 | Structure Job Requirements | N-D02 | R-D02 | `custom_agent/handlers.py::_analyze_job`; `job_agent/domain.py` | Return stable requirement IDs and normalize compound groups | `tests/test_grouped_scoring.py` |
| UC.1.3 | Identify Resume Evidence | N-D03 | R-D03 | `custom_agent/handlers.py::_analyze_resume`, `_validate_evidence` | Reject extracted quotations not present in the supplied resume | `tests/test_custom_agent.py::test_custom_loop_retries_then_discards_non_verbatim_model_evidence` |
| UC.1.4 | Match Requirements to Evidence | N-D02, N-D03 | R-D04 | `custom_agent/handlers.py::_match_skills`; `job_agent/domain.py` | Associate requirement IDs with grounded evidence and explicit match/gap states | `tests/test_custom_agent.py::test_skill_matching_normalizes_evidence_and_restores_exact_resume_text` |
| UC.1.5 | Prepare Targeted Resume Draft | N-D02, N-D03 | R-D05 | `custom_agent/handlers.py::_write_resume`; `job_agent/prompts.py` | Generate structured claims with known evidence/source IDs; reject generated legacy IDs | `tests/test_custom_agent.py::test_generated_and_revised_resumes_cannot_use_legacy_sources` |
| UC.1.6 | Verify Generated Claims | N-D03 | R-D06 | `custom_agent/handlers.py::_verify_resume`; `job_agent/quality.py` | Fail unsupported/unknown evidence claims; prohibit approval after failed verification | `tests/test_custom_agent.py::test_verifier_rejects_claim_without_evidence_ids`; `test_failed_verification_cannot_be_approved_but_can_be_revised` |
| UC.1.7 | Present Results for User Approval | N-D01, N-D04 | R-D07 | `custom_agent/state.py`; `api/routes/runs.py`; `web_app/app.js` | Expose draft and verification at durable awaiting_review state; do not auto-approve | `tests/test_custom_agent.py::test_complete_happy_path_pauses_then_approves` |
| UC.1.8 | Review and Approve Tailored Resume | N-D01, N-D04 | R-D08 | `custom_agent/loop.py`; `custom_agent/policy.py`; `api/routes/runs.py` | Explicit approval produces approved; rejection with feedback revises and returns to review | `tests/test_custom_agent.py::test_pause_reject_revise_verify_and_pause_again`; `test_stale_version_and_duplicate_review_are_rejected` |
| X.F.4 | Maintain Workflow State | N-D04 | R-D09 | `custom_agent/repository.py`; `migrations/` | After reopening SQLite, recover awaiting_review and persist approval; atomic state/events | `tests/test_custom_agent.py::test_new_repository_instance_recovers_awaiting_review`; `test_state_event_projection_roll_back_together_on_event_conflict` |

Evidence targets refer to existing tests. They do not imply execution; see the separate validation record. Matching/drafting effectiveness and semantic truthfulness still require real-material human assessment beyond deterministic ID/quotation checks.

## External functions

X.F.1: workstation supplies controlled inputs/decisions → R-D01/R-D08.
X.F.2: posting source supplies job information → R-D02.
X.F.3: approved model service provides bounded structured analysis → R-D04/R-D05/R-D06; provider approval remains unverified.
X.F.4: SQLite maintains state → R-D09.
X.F.5: workstation supplies resume source evidence → R-D03.

## Behavior discrepancy and change constraints

The diagram places UC.1.2 before UC.1.3; the implementation extracts resume evidence first. Both complete before UC.1.4. Resolve whether these steps may commute or align the implementation/model after team review.

Future AI-generated code must cite a requirement, allowed files, input/output contract, acceptance criterion and non-goals. Work one bounded change at a time; inspect its diff and execute the relevant tests. Do not generate a replacement project from a broad product description. Existing implementation history is not evidence that this new specification constrained earlier generation.

## UI path traceability

The Web Materials path implements the same capability sequence through application packs: `api/pack_routes.py` → `agent_runtime/application_pack/workflow.py` (draft/revise) → `verifier.py` (claims) → `repository.py`/`policy.py` (review/state). `web_app/app.js::renderPackDetail` displays a verification badge and approval/regeneration controls; it does not expose a complete claim-level verification report in its material text dialog. Use pack-detail API JSON for detailed verification evidence. Reject in this UI and Regenerate are separate actions; the custom `/runs` rejection-with-feedback loop has a different API contract.

Relevant existing evidence targets: `tests/test_application_pack.py::test_pack_resume_cover_question_and_approval`, `test_pack_api_and_safe_chrome_rendering`, `test_integrated_pack_review_survives_database_restart`. Present these separately from custom-loop checks and record actual execution results.
