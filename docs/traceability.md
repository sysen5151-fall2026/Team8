# Requirements traceability — model → requirement → code → test

Baseline: [Functional Architecture](course/evidence/architecture-function.pdf), Table 2 (pp.6–7); [Architecture Form](course/evidence/architecture-form.pdf), Tables 14a–17 (pp.23–27). IDs are transcribed from these reports, not the Athena classroom example. One row per FR and component requirement. Test docstrings quote the corresponding requirement. Paths below are under `backend/eregion/domain/`; test names are in `tests/test_functional_requirements.py`.

These are retrospective mappings of an existing application plus this implementation increment. We do not claim the old code was developed test-first. An offline acceptance example demonstrates the stated behavior under its fixtures; it does not close every quantitative report criterion.

| Function | Requirement | Parent requirement(s) | Requirement text | Module / handler | Test | Evidence scope |
|---|---|---|---|---|---|---|
| F.1 | FR-01 | SR-01 | The Job Agent System shall receive and validate confirmed user inputs, job posting information, and resume source evidence before tailoring begins. | `workflow/handlers.py::_validate_input` | `test_FR_01_validate_inputs` | Offline behavioral example; broader acceptance remains report-defined |
| F.2 | FR-02 | SR-01 | The Job Agent System shall structure job posting information into required qualifications, preferred qualifications, and job constraints. | `workflow/handlers.py::_analyze_job` | `test_FR_02_structure_job_requirements` | Offline behavioral example; broader acceptance remains report-defined |
| F.3 | FR-03 | SR-02 | The Job Agent System shall identify resume evidence supporting candidate claims and retain references to the source material. | `workflow/handlers.py::_analyze_resume, _validate_evidence` | `test_FR_03_identify_resume_evidence` | Offline behavioral example; broader acceptance remains report-defined |
| F.4 | FR-04 | SR-02; SR-07 | The Job Agent System shall match structured job requirements to resume evidence and record matches, gaps, and uncertainties. | `workflow/handlers.py::_match_skills` | `test_FR_04_match_requirements_to_evidence` | Offline behavioral example; broader acceptance remains report-defined |
| F.5 | FR-05 | SR-01; SR-12 | The Job Agent System shall prepare and revise a tailored resume draft using job requirements, resume evidence, and approved model analysis. | `drafting.py::execute_drafting; workflow/handlers.py::_write_resume, _revise_resume` | `test_FR_05_prepare_and_revise_resume_draft` | Offline behavioral example; broader acceptance remains report-defined |
| F.6 | FR-06 | SR-02 | The Job Agent System shall verify generated resume claims against available evidence before review. | `resume_verification.py::verify_resume_structure; workflow/handlers.py::_verify_resume` | `test_FR_06_verify_generated_claims` | Offline behavioral example; broader acceptance remains report-defined |
| F.7 | FR-07 | SR-03 | The Job Agent System shall present the tailored draft, evidence, findings, and decision context and record the user approval or revision decision. | `workflow/analysis.py::review; results.py::public_result` | `test_FR_07_present_and_record_decision` | Offline behavioral example; broader acceptance remains report-defined |
| F.8 | FR-08 | SR-03; SR-09 | The Job Agent System shall preserve and recover the reviewed version, findings, decision, and workflow state. | `workflow/repository.py::StateRepository` | `test_FR_08_preserve_workflow_records` | Offline behavioral example; broader acceptance remains report-defined |
| F.5.1 | CR-01 | FR-05 | The Resume Drafting Subsystem shall accept Evidence Matching Results from the Evidence Matching Subsystem while preserving the specified matching fields and evidence identifiers. | `drafting.py` | `test_CR_01_preserve_matching_fields` | Offline component/interface verification |
| F.5.3 | CR-02 | FR-05 | The Resume Drafting Subsystem shall accept Model Analysis Results from the Approved LLM Service and associate each result with its originating request and draft version. | `drafting.py` | `test_CR_02_correlate_out_of_order_results` | Offline component/interface verification |
| F.5.1 | CR-03 | FR-05 | The Resume Drafting Subsystem shall accept Recovered Workflow Context from the Workflow Records Subsystem and preserve its draft version, draft content, and pending-work information. | `drafting.py` | `test_CR_03_preserve_recovered_context` | Offline component/interface verification |
| F.5.2 | CR-04 | FR-05 | The Resume Drafting Subsystem shall accept Revision Instructions from the Review Management Subsystem and retain their content and target draft-version association. | `drafting.py` | `test_CR_04_preserve_revision_target` | Offline component/interface verification |
| F.5.3 | CR-05 | FR-05; SYS-NF-02 | The Resume Drafting Subsystem shall provide each Model Analysis Request to the configured Approved LLM Service endpoint with a request correlation identifier. | `drafting.py; model_endpoint_policy.py; model.py` | `test_CR_05_unique_model_request_identifiers` | Offline component/interface verification |
| F.5.3 | CR-06 | FR-05 | The Resume Drafting Subsystem shall provide a Tailored Resume Draft to the Claim Verification Subsystem while preserving its draft version and required evidence identifiers. | `drafting.py` | `test_CR_06_preserve_draft_version_and_evidence` | Offline component/interface verification |
| F.5.1 | CR-07 | FR-05 | The Resume Drafting Subsystem shall generate a tailored resume draft from Evidence Matching Results containing all sections required by the selected resume template. | `drafting.py; workflow/handlers.py` | `test_CR_07_required_template_sections` | Offline component/interface verification |
| F.5.2 | CR-08 | FR-05 | The Resume Drafting Subsystem shall apply all applicable valid Revision Instructions to the identified resume draft version while preserving required evidence associations. | `drafting.py; workflow/handlers.py` | `test_CR_08_apply_revision_with_evidence` | Offline component/interface verification |
| F.5.3 | CR-09 | FR-05; SYS-NF-04 | The Resume Drafting Subsystem shall request model analysis and integrate the correlated Model Analysis Results into the identified draft, completing C.9 processing within 90 seconds in at least 18 of 20 valid runs. | `drafting.py` | `test_CR_09_measure_complete_component_interval` | Controlled-clock measurement check only; real-provider 18/20 target NOT measured |
| F.5.3 | CR-10 | FR-05; SYS-NF-02 | The Resume Drafting Subsystem shall exchange correlated model-analysis requests and results through the configured Approved LLM Service interface and prevent transmission of resume content to unapproved endpoints. | `drafting.py; model_endpoint_policy.py; model.py` | `test_CR_10_block_unapproved_endpoint_before_model_creation` | Offline component/interface verification |

## System qualities and remaining evidence

| ID | Allocation / method | Executable evidence | Acceptance status |
|---|---|---|---|
| SYS-NF-01 | F.6 / C.10; 95% unsupported-claim recall and ≤10% false flags | FR-06 and existing verifier regression tests | Not measured on the required two-reviewer 100-claim / 20-case set |
| SYS-NF-02 → C9-NF-01 | F.5.3 / CR-10; equivalence | `test_CR_10_block_unapproved_endpoint_before_model_creation`, `test_C9_NF_01_request_hook_blocks_redirect_and_path_escape` | Implemented in explicitly configured course profile, shared model path; not a system-wide plugin/network sandbox |
| SYS-NF-03 → C9-NF-02 | F.8 storage + F.5.1 recovery; synthesis | CR-03 plus `test_analysis_workflow_state.py::test_new_repository_instance_recovers_awaiting_review` | Context and repository recovery verified; 20 full service-process restart trials remain acceptance work |
| SYS-NF-04 → C9-NF-03 | F.5.3 / CR-09; apportionment | `draft_context.elapsed_seconds`, `within_component_budget`, CR-09 clock test | Instrumented; live provider 90s/120s targets not claimed |
| SYS-NF-05 | F.7 + workstation | Existing review APIs and UI | Five first-time consenting pilot users not tested |

## Input/output requirements (system report Table 5)

Generated system numbers are qualified with `SYS:` here to avoid collisions with C.9's generated numbers.

| Report ID | Exchange | Function / implementation | Behavioral evidence |
|---|---|---|---|
| SYS:1.1.1 | Approval Decision | F.7 `workflow/analysis.py::review` | FR-07; stale-version and duplicate-review regressions |
| SYS:1.1.2 | Confirmed User Inputs | F.1 `/runs`, `api/schemas/runs.py` | FR-01; API invalid-input regressions |
| SYS:1.1.3 | Job Posting Information | F.1/F.2 `_validate_input`, `_analyze_job` | FR-01, FR-02 |
| SYS:1.1.4 | Model Analysis Results | F.5.3 `drafting.py::integrate_model_result` | CR-02, CR-06 |
| SYS:1.1.5 | Recovered Workflow State | F.8 `StateRepository.require` | FR-08 and repository restart regression |
| SYS:1.1.6 | Resume Source Evidence | F.1/F.3 `_analyze_resume`, `_validate_evidence` | FR-03 |
| SYS:1.2.1 | Approval Package | F.7 `results.py`, `/runs/{run_id}` | FR-07, API regression suite |
| SYS:1.2.2 | Model Analysis Request | F.5.3 `prepare_request`, `model.py::invoke_structured` | CR-05 and transport correlation test |
| SYS:1.2.3 | Workflow State Update | F.8 `StateRepository.save` | FR-08; atomic save/event rollback regressions |

The report's external interfaces are local HTTP/JSON user interaction, user-selected webpage/job data, selectable-text resume data, configured model HTTP transport, and SQLite persistence. See [entry points](route-table.md) and [C.9 contracts](../contracts/api-v1.yaml).
