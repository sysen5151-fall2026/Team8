# C.9 Resume Drafting Subsystem — Chapters 5, 7, 8 and 9

The selected parent is **F.5 Prepare and Revise Resume Draft**, satisfying **FR-05**. The selected second-level implementation covers **F.5.1 Draft Tailored Resume**, **F.5.2 Apply Revision Instructions**, and **F.5.3 Request and Integrate Model Analysis**. Source: Architecture Form Figure 7/Table 7 (p.12), Tables 14a–17 (pp.23–27), Table 22 (p.33). The [source PDF](evidence/architecture-form.pdf) retains the original Innoslate diagrams. The diagram below is a code crosswalk, not an edited Innoslate export.

```mermaid
flowchart LR
  C8["C.8 Evidence Matching"] --> F51["F.5.1 Draft Tailored Resume"]
  C12["C.12 Recovered Workflow Context"] --> F51
  F51 -->|Initial Tailored Resume Draft| F52["F.5.2 Apply Revision Instructions"]
  C11["C.11 Revision Instructions"] --> F52
  F52 -->|Revised Resume Draft| F53["F.5.3 Request and Integrate Model Analysis"]
  F53 -->|Model Analysis Request| LLM["Approved LLM Service"]
  LLM -->|Model Analysis Results| F53
  F53 -->|Tailored Resume Draft| C10["C.10 Claim Verification"]
```

Revision is conditional; a first draft does not require revision instructions. Recovered context is optional for new work. As the report states, the model exchange is a request/response interaction, not an extra sequencing dependency imposed by diagram arrow placement.

## Component boundary and ICOM → code

| ICOM role | Report flow/control/mechanism | Code |
|---|---|---|
| Input | Evidence Matching Results (supported matches, gaps, uncertainties, source IDs) | `AgentState.skill_match`, `resume_analysis`, `job_analysis`; `accept_matching_results` deep-validates/copies without dropping fields |
| Input | Recovered Workflow Context | `RecoveredWorkflowContext(state, pending_work)`; `recover_drafting_context`; production C.12 loads `AgentState` through `StateRepository` |
| Input | Revision Instructions, associated with reviewed version | `RevisionInstructions(run_id, target_version, content)`; `accept_revision`; production `/runs/{id}/review` enforces optimistic version control |
| Input | Model Analysis Results | `ModelAnalysisResult(request_id, run_id, draft_version, draft)` |
| Control | Template sections, evidence provenance, revision target, approved endpoint | `AgentState.required_resume_sections`, known evidence IDs, request identity, `JOB_AGENT_APPROVED_MODEL_ENDPOINT` |
| Output | Model Analysis Request | `DraftRequest`; correlation metadata is included by `invoke_structured` in the outbound model request |
| Output | Tailored Resume Draft to C.10 | `DraftPackage`; actual workflow supplies `tailored_resume` plus durable `draft_context` and then advances to `VERIFY_RESUME` |
| Mechanism | Draft Generation, Revision Processing, Model Integration Modules | `JobAgentStepHandler._generate_resume`, `_apply_revision`; `drafting.execute_drafting`, `integrate_model_result`; injected model callable and shared configured transport |

`DraftRequest.draft_version` identifies the **input state version used to generate the result**. C.12 increments the state version on saving the resulting transition. Review uses that saved current version, not the input request version. Request UUID plus run ID plus input version uniquely associates a response with the generation operation. The integration port is stateless: callers must retain the authoritative outstanding request; supplying an arbitrary matching pair is not authorization to update a saved workflow. C.12's optimistic save prevents stale writes.

The existing synchronous model adapter returns within its originating invocation; the adapter binds that response to the request tuple. Independently delivered responses must supply the tuple and pass `integrate_model_result`; arrival order is never used. `required_resume_sections=[]` uses the existing writer's source-derived foundational sections. A caller can supply an explicit section checklist through the internal `AgentState` contract; omissions then fail before handoff. A cited evidence ID proves a reference exists, not that the claim is true: F.6 still performs structural and factual verification.

## Executable internal flows

`contracts/api-v1.yaml` is generated from real FastAPI ports and their Pydantic schemas. Each operation contains `x-function-id`, `x-decomposes: F.5`, and `x-internal: true`.

| Endpoint | Input | Output / flow | Errors |
|---|---|---|---|
| POST `/internal/f5/draft` | Complete `AgentState` matching context | `AgentState` containing Initial Tailored Resume Draft and correlation metadata | 422 incomplete context, missing required section, invalid evidence reference |
| POST `/internal/f5/revise` | State + versioned instructions | State containing Revised Resume Draft | 422 missing draft, stale target, invalid instructions or required state |
| POST `/internal/f5/integrate` | Outstanding `DraftRequest` + `ModelAnalysisResult` | `DraftPackage` to F.6 | 422 wrong request/run/version, invalid references/template |
| POST `/internal/f5/recover` | C.12 `RecoveredWorkflowContext` | Equal-valued, independently validated context | 422 invalid state/schema |

The stateless integration port has no full-operation start time and returns null timing/budget fields; it does not invent a zero-second success.

These are local developer/component ports, not an alternate approval path. Draft/revise reuse the same implementation as the normal `/runs` workflow. They do not persist, approve, submit a job application, or bypass F.6. `/runs` is the complete checkpointed acceptance path. The broader Materials/application-pack and autonomous application UI are retained upstream capabilities with separate orchestration; C.9 changes here do not claim complete conformance for those paths.

## Component requirements and generated IDs

[Traceability](../traceability.md) contains the full shall statements and test names.

| Report ID | Generated ID | Kind | Child allocation |
|---|---|---|---|
| CR-01 | 1.1.1 | Matching input | F.5.1 |
| CR-02 | 1.1.2 | Correlated model-result input | F.5.3 |
| CR-03 | 1.1.3 | Recovered-context input | F.5.1 |
| CR-04 | 1.1.4 | Revision input | F.5.2 |
| CR-05 | 1.2.1 | Model-request output | F.5.3 |
| CR-06 | 1.2.2 | Draft output to C.10 | F.5.3 |
| CR-07 | 1.4.1 | Template-complete drafting | F.5.1 |
| CR-08 | 1.4.2 | Apply applicable revisions | F.5.2 |
| CR-09 | 1.4.3 | Model integration and 90-second processing target | F.5.3 |
| CR-10 | Supplemental | Approved external interface | F.5.3 |

The form describes nine generated requirements plus supplemental CR-10, so there are ten report requirements. We retain both generated IDs and report IDs rather than dropping CR-10 or confusing function IDs with requirement parents.

## Nonfunctional flow-down

**Equivalence — SYS-NF-02 → C9-NF-01 / CR-10.** The same zero-disclosure-to-unapproved-endpoints rule applies to the shared model transport at C.9. Configure `JOB_AGENT_COURSE_PROFILE=1`, `JOB_AGENT_APPROVED_MODEL_ENDPOINT`, and matching `LLM_BASE_URL`. The course profile fails closed when the approval setting is missing. Each HTTP request is checked against the approved inference URL, redirects are disabled, and environment proxy inheritance is disabled. Endpoint policy is included in model cache identity. This is an application transport boundary for the shared model path; plugins, browser tools, separately implemented provider adapters and a local operator are outside this proof. This local application is not a hosted multi-user security boundary.

**Apportionment — SYS-NF-04 → C9-NF-03 / CR-09.** The report allocates 10s input/matching + 90s C.9 + 10s verification + 5s presentation + 5s reserve = 120s. `execute_drafting` starts a monotonic timer before accepting complete input, stops after writer return and integration, and records the full interval including external waiting. An over-budget draft is recorded as such; the measurement flag is not a hard cancellation guarantee. The controlled-clock test checks the measurement and threshold, not live provider speed. Real acceptance requires 18/20 complete valid runs within 90s and separately 18/20 system runs within 120s.

**Synthesis — SYS-NF-03 → C9-NF-02 / CR-03.** C.12 owns atomic durable state/events; C.9 owns unchanged recovery of version, draft and pending work. Both are necessary. Twenty serialization/context examples and repository reopen regression tests do not substitute for twenty full service restart trials.

## Source reconciliation

The mission and stakeholder reports define the user-approved, evidence-grounded tailoring boundary. The later functional/form reports supply FR-01–FR-08 and CR-01–CR-10. Earlier stakeholder SR-07 is project decision-ready business evidence, SR-09 is platform supportability, and SR-12 is external-service monitoring; later functional tables use shorter, narrower labels for these same IDs. This submission preserves the source parent links but does not reinterpret earlier stakeholder requirements as fully satisfied by matching, storage or latency tests. The system report's external SQLite interface and later form's internal C.12 subsystem describe different abstraction boundaries. They are recorded as source-model differences rather than silently renumbered.

The current workflow extracts resume evidence before structuring job requirements; both finish before matching. The report numbering is an allocation hierarchy, not a claim that numeric order is the implementation execution order. Existing milestone screenshots remain dated historical evidence. No Innoslate workspace has been modified by this code submission.
