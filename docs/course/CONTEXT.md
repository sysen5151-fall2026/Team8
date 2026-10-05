# System context and operational concept

## Evidence and approval status

Primary source: [Business and Mission Analysis](evidence/business-mission-analysis.pdf), September 17, 2026, sections 3.2.1–3.2.9, pp.10–22; supporting [Stakeholder Needs and Requirements Definition](evidence/stakeholder-needs-requirements.pdf), October 1, 2026. The supplied report now supplies the OpsCon narrative and external-system inventory. Separate instructor/team approval records were not provided. This context summarizes the report rather than inventing a new operational concept.

## Mission and system of interest

Help a job seeker prepare a relevant, truthful tailored resume while retaining control of inputs and final approval. The system of interest is the Job Agent System: input handling, job structuring, resume evidence identification, matching, drafting, verification and presentation for approval. Human decision-making, public job publishers, the model provider and the SQLite repository are external participants in the supplied behavior model.

SQLite is deployed locally alongside the application, but is shown as an external repository participant in this behavioral boundary. Deployment co-location does not change that model boundary.

## External-system inventory

| Model participant | Actions/exchanges | Implementation interface | Constraint |
|---|---|---|---|
| Job Seeker Workstation | X.F.1 user inputs/decisions; X.F.5 resume source; UC.1.8 review/approve; confirmed user, resume source, approval decision | Web workspace, Chrome panel; API input/review routes | User chooses source and explicitly approves; no automatic submission |
| Public Job | X.F.2 job posting information → job posting | Browser page extraction or pasted/saved description | Posting is target information, never proof of candidate experience |
| Approved LLM Service | X.F.3 model-based analysis; model analysis exchanges around match/draft | `job_agent/model.py`, `custom_agent/handlers.py` | Approval of a particular provider is not evidenced; configure only a course/team-approved service |
| SQLite Repository | X.F.4 maintain workflow state, including approval decision | `custom_agent/repository.py`, `api/db.py`, Alembic migrations | Durable states/events; local resume and job data require appropriate handling |

## Primary operational scenario

1. User supplies/controls resume and target posting (X.F.1, X.F.2, X.F.5 → UC.1.1).
2. System structures target requirements (UC.1.2) and identifies factual resume evidence (UC.1.3).
3. Model assistance plus deterministic normalization matches requirements to evidence (UC.1.4/X.F.3).
4. System drafts a tailored resume from available evidence (UC.1.5/X.F.3).
5. System checks generated claims and source references (UC.1.6); failures trigger bounded revision or an explicitly unverified review state.
6. System presents the draft and verification result (UC.1.7) as an approval package.
7. User reviews and approves or requests revision (UC.1.8); decision and workflow state persist (X.F.4).

The diagram orders job structuring before resume evidence identification. The active custom implementation extracts/validates resume evidence before structuring the job; both precede matching. This is a sequencing discrepancy to resolve with the model owner, not an exact behavioral equivalence claim.

## Scope and extensions

Included: controlled inputs, matching, supported drafting, verification, review and persisted decisions. Outside the primary scenario: automatic application submission, job-site login bypass, OCR, multi-user hosted access. Cover letters, interviews, memory, skills and multi-agent application packs exist in code but should be identified as extensions, not used as substitutes for the modeled resume path.

## External assets and interfaces from Figure 1

| Asset ID | Report asset | Boundary interface |
|---|---|---|
| C.0 | Job Agent System (JobHunter AI system of interest) | Coordinates the primary workflow |
| X.C.1 | Job Seeker Workstation | User Interface |
| X.C.2 | Public Job Webpage | Job Posting Interface |
| X.C.3 | Approved LLM Service | Model Service Interface |
| X.C.4 | SQLite Repository | Persistence Interface |
| X.C.5 | User-Controlled Resume Data | Resume Data Interface |

X.C.5 is an explicit external asset in the system-context report. The original inventory's workstation resume exchange represents the user providing that source; it does not replace the distinct Resume Data Interface. Resume data remains candidate evidence; job-posting data remains target information.

The mission success measure is the human-reviewed unsupported claim rate. Threshold and evaluation dataset are not yet defined in the report. Acquisition, deployment, support and retirement concepts are in Mission section 3.3; they include version-controlled prompts/schemas, approved configuration, recovery, retention and final data disposition. These are intended controls, not claims that all are implemented.
