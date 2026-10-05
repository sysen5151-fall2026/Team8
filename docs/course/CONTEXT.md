# System context and operational concept

## Evidence and approval status

Source: [supplied use-case diagram](evidence/use-case.jpg). The user describes this as the team's use case. The diagram establishes action IDs and participants; it does not contain the approved stakeholder-needs wording or a complete OpsCon. The operational narrative below is a diagram-grounded working interpretation awaiting reconciliation with that baseline.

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
