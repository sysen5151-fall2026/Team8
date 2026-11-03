> Historical Milestone 1 stakeholder baseline. Current F.1–F.8 / C.9 implementation and renamed paths: [traceability](docs/traceability.md), [component specification](docs/course/COMPONENT_SPECIFICATION.md). SR wording differs between report editions; see the reconciliation notes there.

# SPEC — report-grounded stakeholder requirements and implementation traceability

## Baseline and authority

Sources: [Stakeholder Needs and Requirements Definition](docs/course/evidence/stakeholder-needs-requirements.pdf), dated October 1, 2026, Table 2 (p.6), Table 6 (pp.16–17), Table 7 (pp.18–19), Figure 18 (p.24), Figure 19 (p.25); [Business and Mission Analysis](docs/course/evidence/business-mission-analysis.pdf), dated September 17, 2026, section 3.2 (pp.10–22).

ST/SN/SR identifiers below come from the team's report. These replace the previous provisional N-D*/R-D* identifiers. Requirement wording is transcribed from Table 7; need descriptions are concise paraphrases. The report is the supplied baseline; instructor approval/sign-off was not independently provided. Existing implementation predates this documentation, so mappings are retrospective and do not prove historical specification-constrained generation.

## Stakeholders

| ID | Report stakeholder |
|---|---|
| ST01 | Students and recent graduates |
| ST02 | University career services and pilot partners |
| ST03 | Company sponsor and executive leadership |
| ST04 | Product development, security and operations teams |
| ST05 | External data and technology providers |
| ST06 | Assurance reviewers |

Mission-report roles map into these groups: job seeker/data owner → ST01; career advisor → ST02; sponsor → ST03; maintainer → ST04; model/browser provider → ST05; privacy/security authority → ST06. These are cross-report alignments, not newly approved stakeholder entities. Recruiters were not added as a baseline stakeholder.

## Effective needs

| Need | Stakeholder | Name | Outcome (paraphrased) |
|---|---|---|---|
| SN-01 | ST01 | Personalized Assistance | Accurate, personalized assistance reflecting resume, preferences and target opportunity. |
| SN-02 | ST01 | Evidence-Grounded Recommendations | Understand supporting evidence and uncertainty for each material recommendation. |
| SN-03 | ST01 | User Approval Control | Review, modify and approve proposed content before finalization. |
| SN-04 | ST01 | Information Protection | Protect resume, preference and job-search information from unauthorized access/use. |
| SN-05 | ST02 | Counseling Support | Reliable support for counseling without replacing professional judgment. |
| SN-06 | ST02 | Pilot Evaluation | Evidence of usefulness, limitations, accessibility and adoption effort. |
| SN-07 | ST03 | Business Value Evidence | Credible user-value, pilot, progress and launch-readiness evidence. |
| SN-08 | ST03 | Controlled Delivery | Visible and controlled scope, cost, schedule and risk. |
| SN-09 | ST04 | Feasible Platform | Supportable platform, clear interfaces, quality criteria and operational information. |
| SN-10 | ST04 | Stable Requirements Baseline | Clear, consistent, testable priorities and controlled baseline changes. |
| SN-11 | ST05 | Controlled Integration | Approved interfaces, data-use boundaries, responsibilities and service expectations. |
| SN-12 | ST05 | Predictable Service | Visible availability, policy, licensing, cost and interruption conditions. |
| SN-13 | ST06 | Responsible Operation | Documented privacy, security, fairness, accessibility, transparency and responsible-use controls. |
| SN-14 | ST06 | Traceable Corrective Action | Findings linked to owners, actions, evidence and closure decisions. |

## Requirement text and acceptance activity

| Requirement | Source need | Report requirement text | Report validation activity | Current evidence/status |
|---|---|---|---|---|
| SR-01 | SN-01 | The JobHunter AI system shall provide personalized job-application assistance using the user’s resume, stated preferences, and target opportunity. | Pilot user review | Implemented capabilities; pilot confirmation of preferences/target fit pending |
| SR-02 | SN-02 | The JobHunter AI system shall identify the evidence supporting each material recommendation and indicate uncertainty when evidence is incomplete. | Content and evidence review | Evidence and verification mechanisms implemented; complete recommendation coverage/UI inspection pending |
| SR-03 | SN-03 | The JobHunter AI system shall allow the user to review, modify, approve, reject, or request revision of proposed application content before it is treated as final. | User acceptance demonstration | Review/approve/reject/regenerate implemented; demonstrate each action and modification before finalization |
| SR-04 | SN-04 | The JobHunter AI system shall protect user resume, preference, and job-search information from unauthorized access or use. | Security and privacy review | Partial controls; no complete security/privacy validation or hosted authorization boundary |
| SR-05 | SN-05 | The JobHunter AI system shall support career-services workflows without preventing professional review or replacing professional judgment. | Pilot workflow review | Human review supported; career-services pilot assessment pending |
| SR-06 | SN-06 | The project shall provide pilot evidence sufficient for career-services partners to evaluate usefulness, limitations, accessibility, and adoption effort. | Pilot evaluation review | Pilot findings not supplied |
| SR-07 | SN-07 | The project shall provide decision-ready evidence of user value, pilot results, project progress, and launch readiness. | Milestone and phase-gate review | Repository and tests contribute evidence; full phase-gate packet pending |
| SR-08 | SN-08 | The project shall maintain visibility of approved scope, cost, schedule, and risk and shall escalate material variances for decision | Status and decision-log review | Project scope/cost/schedule/risk and variance logs not supplied |
| SR-09 | SN-09 | The platform shall provide interfaces, quality criteria, and operational information sufficient for implementation, testing, deployment, and support. | Design and readiness review | Architecture, interfaces, migrations and tests present; readiness review pending |
| SR-10 | SN-10 | The project shall maintain clear, consistent, and testable priorities and shall record approved changes to the requirements baseline. | Requirements and change review | Report baseline and Git changes recorded; team-approved change records pending |
| SR-11 | SN-11 | The project shall define and maintain approved interfaces, data-use conditions, responsibilities, and service expectations for each external provider. | Interface and provider review | Interface inventory documented; provider approval/service records pending |
| SR-12 | SN-12 | External services used by JobHunter AI shall be monitored for availability, policy changes, licensing restrictions, cost changes, and planned interruptions | Service review and contingency check | Provider monitoring record not supplied |
| SR-13 | SN-13 | The JobHunter AI system shall provide documented controls and evidence for privacy, security, fairness, accessibility, transparency, and responsible use | Assurance review and evidence inspection | Evidence-grounding and review controls present; fairness/accessibility/privacy assurance evidence incomplete |
| SR-14 | SN-14 | The project shall trace significant findings to responsible owners, corrective actions, supporting evidence, and closure decisions. | Innoslate trace review | Issue/corrective-action register with owners and closure evidence pending |

## Primary action → function → need/requirement → code → evidence

| Action | Function | Need / requirement | Implementation | Evidence / remaining acceptance |
|---|---|---|---|---|
| UC.1.1 | Receive User-Controlled Inputs | SN-01/SR-01; SN-03/SR-03 | `api/schemas/runs.py`; `custom_agent/handlers.py::_validate_input`; `web_app/` | Empty-input API tests passed; user confirms actual profile/preferences/target inputs in demo |
| UC.1.2 | Structure Job Requirements | SN-01/SR-01; SN-02/SR-02 | `_analyze_job`; `job_agent/domain.py` | Show complete requirement groups and retained constraints; offline handler checks passed |
| UC.1.3 | Identify Resume Evidence | SN-02/SR-02 | `_analyze_resume`, `_validate_evidence` | Existing non-verbatim evidence rejection checks passed; inspect real source quotes |
| UC.1.4 | Match Requirements to Evidence | SN-01/SR-01; SN-02/SR-02 | `_match_skills`; `job_agent/domain.py` | Show evidence and incomplete/missing/confirmation classifications; human relevance assessment pending |
| UC.1.5 | Prepare Targeted Resume Draft | SN-01/SR-01; supporting SN-02/SR-02 | `_write_resume`; `job_agent/prompts.py` | Show target-specific draft and source IDs; pilot user confirmation pending |
| UC.1.6 | Verify Generated Claims | SN-02/SR-02; contributes SN-13/SR-13 | `_verify_resume`; `job_agent/quality.py`; application-pack `verifier.py` | Evidence/source checks and failed-verification approval block tests passed; human claim review still required |
| UC.1.7 | Present Results for User Approval | SN-03/SR-03; supporting SN-02/SR-02 | state/public projections; `api/routes/runs.py`; `web_app/app.js` | Show reviewable draft and verification; detailed claim report via pack API |
| UC.1.8 | Review and Approve Tailored Resume | SN-03/SR-03 | `custom_agent/loop.py`, `policy.py`; pack review APIs | Review/approval/revision/state tests passed; demonstrate all SR-03 decisions in UI/API |
| X.F.1 | Provide User Inputs and Decisions | SN-01/SR-01; SN-03/SR-03; contributes SN-04/SR-04 | Web/extension editable inputs and decision routes | User-invoked input/review; does not establish full information protection |
| X.F.2 | Provide Job Posting Information | SN-01/SR-01 | Chrome current-page extraction / saved job input | Show selected source and manual correction |
| X.F.3 | Provide Model-Based Analysis | SN-01/SR-01; SN-02/SR-02 | `job_agent/model.py`; structured prompts/handlers | Offline checks stub model outputs; record approved live provider separately |
| X.F.4 | Maintain Workflow State | Supports SN-09/SR-09; contributes SN-03/SR-03 | SQLite repositories and Alembic | Persist/reopen review tests passed; not sufficient to satisfy project-level SR-08 |
| X.F.5 | Provide Resume Source Evidence | SN-02/SR-02; contributes SN-13/SR-13 | Resume upload/extraction and evidence records | Real quotations/source IDs; no invented candidate facts |

“Contributes/supports” does not mean full requirement satisfaction. Innoslate satisfaction relationships are model assertions, not completed validation results. The eight primary actions do not collectively prove all fourteen requirements.

## UI implementation path

Web Materials uses `api/pack_routes.py` → `agent_runtime/application_pack/workflow.py` → `verifier.py` → `repository.py`/`policy.py`. Custom `/runs` uses the narrower custom runtime. `renderPackDetail` shows a verification badge and approval/rejection/regeneration actions; detailed verification/evidence is available in pack-detail JSON. UI Reject and Regenerate are separate actions; custom `/runs` rejection feedback enters its revision loop. Present these routes accurately and verify modification before finalization for SR-03.

## Mission measure and unresolved model issues

- Mission success measure (Mission report p.7): unsupported claims / total generated claims, determined by human ground-truth comparison with the original resume. Report categories include supported, partially supported, unsupported and requiring confirmation. Dataset, category-handling rules, sample size and acceptance threshold remain to be specified. Passing scripted tests does not measure this rate.
- Stakeholder report Figure 17/p.23 links SR-08 (project scope/cost/schedule/risk control) to X.F.4 (workflow state). This link is insufficient by itself. Retain it as a reported relationship but require project status, risk, variance and decision logs for SR-08 acceptance.
- Diagram orders UC.1.2 before UC.1.3; custom implementation extracts resume evidence first. Both precede matching. Team/model owner must decide whether order may commute or align artifacts.
- Mission section 3.2.9 describes the initial all-stub skeleton; current implementation is a later increment. Demo records must identify their commit and real/stub participants.
- Innoslate's reported 100% requirement-quality result is not evidence of system compliance or stakeholder validation.

## AI-assisted development constraints

Every future code task must cite an SR requirement and derived acceptance contract, allowed files, input/output contract, non-goals and focused checks. Record actual prompt/output/diff/model metadata when known, results and human disposition. Do not generate the entire project from a broad idea. The prompt log contains labeled examples, not invented historical prompts.


## Live demonstration evidence — 2026-10-05

[Capture manifest and gallery](docs/course/evidence/ui/README.md) links the Materials UI path to UC.1.1–UC.1.8 and X.F.4, with real model calls, synthetic inputs, verified tailored resume, explicit item approval and persisted state after a server restart. This supplies observed implementation evidence for SR-01/SR-02/SR-03. It does not close pilot review, complete recommendation coverage, governance requirements or all stakeholder acceptance criteria. The resume item is approved; the pack is still awaiting its cover letter.
