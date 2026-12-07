# Implementation and integration

## Purpose and consolidated implementation record

JobHunter AI turns a confirmed resume and job posting into an evidence-linked draft that the applicant can revise and approve. The course baseline is the checkpointed /runs workflow. Its critical boundary is where a model response becomes a claim in someone’s resume. The implementation therefore separates draft generation, evidence verification and version-specific approval.

| Need or inherited constraint | Parent → requirement | Function | Module / handler | Regression test |
| --- | --- | --- | --- | --- |
| SN-01 | SR-01 → FR-01 | F.1 | workflow/handlers.py::_validate_input | test_FR_01_validate_inputs |
| SN-01 | SR-01 → FR-02 | F.2 | workflow/handlers.py::_analyze_job | test_FR_02_structure_job_requirements |
| SN-02 | SR-02 → FR-03 | F.3 | workflow/handlers.py::_analyze_resume, _validate_evidence | test_FR_03_identify_resume_evidence |
| SN-02, SN-07 | SR-02; SR-07 → FR-04 | F.4 | workflow/handlers.py::_match_skills | test_FR_04_match_requirements_to_evidence |
| SN-01, SN-12 | SR-01; SR-12 → FR-05 | F.5 | drafting.py::execute_drafting; workflow/handlers.py::_write_resume, _revise_resume | test_FR_05_prepare_and_revise_resume_draft |
| SN-02 | SR-02 → FR-06 | F.6 | resume_verification.py::verify_resume_structure; workflow/handlers.py::_verify_resume | test_FR_06_verify_generated_claims |
| SN-03 | SR-03 → FR-07 | F.7 | workflow/analysis.py::review; results.py::public_result | test_FR_07_present_and_record_decision |
| SN-03, SN-09 | SR-03; SR-09 → FR-08 | F.8 | workflow/repository.py::StateRepository | test_FR_08_preserve_workflow_records |
| SN-01, SN-12 | FR-05 → CR-01 | F.5.1 | drafting.py | test_CR_01_preserve_matching_fields |
| SN-01, SN-12 | FR-05 → CR-02 | F.5.3 | drafting.py | test_CR_02_correlate_out_of_order_results |
| SN-01, SN-12 | FR-05 → CR-03 | F.5.1 | drafting.py | test_CR_03_preserve_recovered_context |
| SN-01, SN-12 | FR-05 → CR-04 | F.5.2 | drafting.py | test_CR_04_preserve_revision_target |
| SN-01, SN-12, SYS-NF-02 | FR-05; SYS-NF-02 → CR-05 | F.5.3 | drafting.py; model_endpoint_policy.py; model.py | test_CR_05_unique_model_request_identifiers |
| SN-01, SN-12 | FR-05 → CR-06 | F.5.3 | drafting.py | test_CR_06_preserve_draft_version_and_evidence |
| SN-01, SN-12 | FR-05 → CR-07 | F.5.1 | drafting.py; workflow/handlers.py | test_CR_07_required_template_sections |
| SN-01, SN-12 | FR-05 → CR-08 | F.5.2 | drafting.py; workflow/handlers.py | test_CR_08_apply_revision_with_evidence |
| SN-01, SN-12, SYS-NF-04 | FR-05; SYS-NF-04 → CR-09 | F.5.3 | drafting.py | test_CR_09_measure_complete_component_interval |
| SN-01, SN-12, SYS-NF-02 | FR-05; SYS-NF-02 → CR-10 | F.5.3 | drafting.py; model_endpoint_policy.py; model.py | test_CR_10_block_unapproved_endpoint_before_model_creation |

Modules are relative to backend/eregion/domain. Test identifiers belong to tests/test_functional_requirements.py. The table covers all eight functional and ten component requirements in the architecture crosswalk. SPEC.md records the broader stakeholder and project-governance requirements and their separate review methods. For example, SR-08 requires project controls and cannot be closed by testing SQLite persistence. See docs/traceability.md for exact shall statements and the limits of each test.

## Provenance across Chapters 1–12

This index groups retained implementation sessions by the model artifacts they used. Chapter order is curricular. A session can span several chapters. The October record contains three translated user messages as well as separately labeled teaching examples. The November record summarizes one implementation session. Zhiyuan Yu confirmed retrospectively that he was the human reviewer for all documented significant generations.

| Chapter | Generation or evidence available | Human reviewer and disposition |
|---|---|---|
| 1 · System context | October milestone import generated context documentation from the supplied diagram and source inventory. | Zhiyuan Yu. The original entry listed team review as pending. |
| 2 · Behavior | The same session documented the primary use case and walking skeleton. A later session captured a live workflow and repaired asynchronous form handling. | Zhiyuan Yu. |
| 3 · Stakeholder needs and requirements | After the team supplied its reports, the assistant replaced provisional IDs with the report’s ST/SN/SR identifiers and flagged a weak SR-08 trace. | Zhiyuan Yu. Reconciliation is recorded. The baseline decision is undocumented. |
| 4 · Top-level functions | The November session mapped F.1–F.8 to implementation and tests. | Zhiyuan Yu. |
| 5 · Function requirements | The same session connected FR-01–FR-08 with named tests. | Zhiyuan Yu. |
| 6 · Use-case tracing | October documentation traced the supplied UC.1.1–UC.1.8 workflow. | Zhiyuan Yu. |
| 7 · Architecture definition | November documentation mapped model interfaces to typed exchanges and checks. | Zhiyuan Yu. |
| 8 · First-level physical architecture | The component specification identifies C.9 and its exchanges with neighboring subsystems. It belongs to the November session. | Zhiyuan Yu. |
| 9 · Second-level architecture | The same session documented and implemented F.5.1–F.5.3 and added CR-01–CR-10 checks. | Zhiyuan Yu. |
| 10 · Executable modeling and simulation | No simulation-generation entry identified in the two cited logs. | No documented generation to attribute. |
| 11 · System analysis | No trade-study-generation entry identified in the two cited logs. | No documented generation to attribute. |
| 12 · Risk assessment | No risk-assessment-generation entry identified in the two cited logs. | No documented generation to attribute. |

**Disposition totals.** In the two records indexed here, **0 documented assumption-to-requirement promotions** and **0 documented human rejections of significant generated outputs** have an explicit disposition. Project-wide totals and clusters are unknown. Replacing provisional IDs with existing report IDs is baseline reconciliation. Automated rejection of an invalid draft is a product test. Neither event meets the respective counting rule. Retained generation evidence clusters around early context and requirements documentation and the November drafting-component implementation.

**Source records.** [October prompts, bounded fix and follow-ups](docs/course/PROMPT_PROVENANCE.md) · [November implementation record](docs/course/CURRENT_PROVENANCE.md). To complete the historical log, reviewers should identify the generation, name the person who reviewed it, record what they accepted or rejected, and cite the corresponding prompt, review comment or decision. For a promotion, include the resulting requirement ID. Count each decision once across chapters.

The repository records a milestone import and a later integration increment. It does not establish twelve separate dated builds. Chapter attribution above describes the evidence recovered for each chapter.

## Integration strategy and sequence

Integrate one applicant workflow incrementally. Exercise the model-result boundary early: a response can pass schema validation while referring to the wrong draft or introducing an unsupported claim. A successful HTTP response therefore cannot serve as the release criterion. This sequence describes the recommended assembly and demonstration order for the current build.

| Action | Mechanisms | Input → output | Exit evidence |
| --- | --- | --- | --- |
| 1. Establish evidence | F.1–F.4 handlers | Confirmed resume and posting → source-linked matches | FR-01 through FR-04 |
| 2. Exercise highest-risk interface | C.9 and approved LLM | Request/run/version tuple → correlated draft result | CR-02, CR-05, CR-10 |
| 3. Verify claims | C.9 to C.10 | Draft and evidence IDs → findings | CR-06 and FR-06 |
| 4. Integrate review and recovery | C.11, C.12 and /runs API | Displayed version and decision → persisted state | FR-07, FR-08 and stale-version check |
| 5. Demonstrate primary thread | Applicant, API, configured provider and store | Synthetic application → reviewed resume | Inspect the supported claims before approval; reopen the saved run |

## Interface verification record

The November 3 verification record is the result source. The six C.9 boundary flows follow Architecture Definition Form, Fig. 7 and Table 7. Refer to contracts/api-v1.yaml and docs/course/COMPONENT_SPECIFICATION.md for typed ports. Ownership below describes implemented responsibilities. Bilateral supplier acceptance and a signed I² export remain unverified.

| Interface / trace | Contract and errors | Volume or timing evidence | Validation / failure owner |
| --- | --- | --- | --- |
| C.8 → C.9 matching / CR-01 | Match fields and evidence identifiers survive handoff; invalid evidence references rejected. | Fixture coverage; production volume open. | C.8 produces matches; C.9 validates inputs. |
| C.12 → C.9 recovery / CR-03 | Typed state plus pending work; recovery port rejects invalid schema. | 20 recovered contexts; 20 whole-service restart trials open. | C.12 loads state; C.9 validates recovered context. |
| C.11 → C.9 revision / CR-04, 08 | Instruction text and target version retained; stale target rejected. | 20 versioned messages; real-output instruction matrix open. | C.11 obtains decision; C.9 checks target before revision. |
| C.9 → approved service / CR-05, 10 | Unique request identity and endpoint policy; unapproved destinations blocked. | Mock transport capture; real-provider latency open. | C.9 constructs request; shared transport checks destination. |
| Approved service → C.9 / CR-02, 09 | Typed result must match run, request and version; mismatches rejected. | 20 out-of-order results; component budget ≤90 s on 18/20 real runs open. | C.9 correlates response before integration. |
| C.9 → C.10 / CR-06, 07 | Draft version, sections and evidence IDs preserved; unknown IDs or missing sections rejected. | Fixture checks; full real-output template matrix open. | C.9 packages draft; C.10 checks claims. |
| Applicant → review API / FR-07, 08 | Decision and expected version required in course profile; stale decision maps to HTTP 409. | Single-run regression; concurrent load open. | API reports conflict; applicant reloads before retry. |

AI containment example: test_FR_06_verify_generated_claims supplies a structured draft containing an unknown evidence ID. The verification step detects the reference failure. CR-02 exercises a different error: valid-looking results arriving out of order. Identity matching prevents assignment to another draft. A real but irrelevant citation can still pass reference checking. Two reviewers must label 100 claims to evaluate that semantic failure mode. No automated retry agreement with the model supplier is recorded.

## Defects and root causes

| Observed defect | Class | Correction and evidence | Earlier chapter / prevention |
| --- | --- | --- | --- |
| Successful form save lost its submit target after an asynchronous request. | Code | Capture the submitted form before awaiting the request; refresh the script asset. October log reports six Python frontend and eighteen JavaScript helper checks passing. | Ch. 6 use-case tracing: test the user-visible post-save state, including reset and refresh. |

For documented product defects with a concrete repair in the cited provenance log, the distribution is code 1, interface specification 0 and requirements 0. That small sample cannot establish the distribution across the project. Four process-cleanup failures and four Chrome setup errors in the broader November run are tracked separately as execution-environment findings. The stale-version and wrong-result tests describe controlled inputs; neither counts as a discovered defect.

## Model and build divergence decisions

| Affected model entity | Build observation | Decision and trace consequence |
| --- | --- | --- |
| Mission §3.2.9 walking skeleton; X.F.3 | Initial model assumed all participants stubbed. The later course path uses real handlers, persistence and configurable inference. | Retain the early baseline; mark the current configuration and actual provider mode for every run. FR-05, FR-08. |
| X.F.4 Maintain Workflow State; SR-08 | Recovery proves durable application state. SR-08 also covers project scope, schedule, costs and risk. | Restrict X.F.4 implementation credit to SR-03 and SR-09. Track project controls independently. |
| F.5 / C.9 and F.7 review | The upstream Materials UI follows application-pack orchestration. The course /runs path uses versioned C.9 integration. | Keep distinct acceptance paths. An October Materials screenshot cannot verify current /runs behavior. FR-05, FR-07. |
| F.5.3 elapsed time; CR-09 | Standalone result integration lacks a full-operation start timestamp. | Return null for elapsed time at that port. Measure from initiation through integration for CR-09. |

## Reproducible build and demonstration

Use a fresh Windows x64 checkout with CPython 3.13.7. Create a new virtual environment, activate it, then install with python -m pip install -c docs/course/windows-course-constraints.txt -r requirements.txt. Run python -m pip check and python -m alembic upgrade head. The constraints capture the active transitive runtime dependency graph from an existing environment with the same requirements. A new environment must pass the course tests to qualify as a reproduced build. The repository CI also defines an Ubuntu/Python 3.12 course job using its original requirements.

For offline verification run python -m pytest tests/test_functional_requirements.py tests/test_course_artifacts.py -q. For the live path configure the approved model ID, secret and matching endpoint in the README, then start Uvicorn. The hosted model starts at the provider; the local API connects on demand. The demo script supplies its own synthetic input and needs no preloaded applicant data. Run python tools/scripts/course_review_demo.py after starting the API. Review the displayed draft and findings before confirming. It exercises revision, a stale-decision conflict, approval and a fresh read of the persisted result.

The October Materials demonstration approved a resume item; cover-letter generation and whole-pack approval were outside that demonstration. Offline model analysis is scripted only in the fixture configuration. The exported mission baseline identifies the initial all-stub skeleton. Naming additional stubbed secondary use cases in the live model requires the current Innoslate inventory.

## Acquisition and supply

Team8 reused Eregion source at c4b8ffc and implemented the course-specific C.9 boundary, version checks and tests. Repository provenance records the source and retained changes; external redistribution rights require inspection of the applicable source terms. The hosted model is an operator-selected service. Its exact deployment ID, price, retention terms and approval must be recorded for the selected deployment. Use synthetic inputs for the demo. Offline fixtures incur no inference charge. The service acceptance criteria include approved-destination checks, correlation, semantic accuracy and measured latency.

| Direct supplied element | Pinned Windows version | Declared license metadata | Reason for reuse / acceptance |
| --- | --- | --- | --- |
| langchain-core | 1.6.3 | MIT License | Structured model interfaces / workflow tests |
| langchain-openai | 1.6.2 | MIT License | Hosted model adapter / transport checks |
| pydantic | 2.13.5 | MIT | Schema validation / malformed input checks |
| python-dotenv | 1.2.3 | BSD-3-Clause | Configuration loading / startup |
| fastapi | 0.141.1 | MIT | HTTP routing / API tests |
| uvicorn | 0.52.4 | BSD-3-Clause | ASGI serving / local startup |
| sqlalchemy | 2.0.52 | MIT | Persistence / reopen checks |
| alembic | 1.20.0 | MIT | Database migrations / fresh schema |
| pytest | 9.1.1 | MIT | Test execution / course suite |
| httpx | 0.28.1 | BSD License | HTTP transport / endpoint checks |
| pyyaml | 6.0.3 | MIT License | Contract parsing / artifact parity |
| mcp | 2.2.0 | MIT License | Tool protocol / import and protocol tests |
| pypdf | 6.19.0 | BSD-3-Clause | PDF input / parser tests |
| reportlab | 5.0.1 | BSD License | Document export / output checks |
| playwright | 1.63.0 | Apache-2.0 | Browser integration / separate browser suite |
| patchright | 1.63.0 | Apache-2.0 | Optional alternate driver / browser suite |
| tzdata | 2026.5 | Apache-2.0 | Time zone data / runtime lookup |

Versions and licenses above come from installed distribution metadata. Python packages are sourced from their named PyPI distributions. No per-call license fee was recorded for these libraries. Runtime libraries process data in the application process; the configured model transport sends permitted inputs to the external provider. Browser integrations can contact external services and sit outside the primary course demo. The constraints file enumerates indirect runtime dependencies. Package acceptance remains conditional on the matching integration test and the applicable distribution license.

## Integration conclusion

The strongest evidence is the chain from a source identifier, through a correlated model result, to a version-bound decision. Remaining acceptance work includes real-provider load and accuracy trials, full restart testing, first-time-user observation, supplier terms for the selected deployment and a dated live Innoslate reconciliation.
