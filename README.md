# SYSEN 5151 Team 8 — JobHunter AI

Evidence-grounded resume tailoring with explicit human review. This course workspace incorporates the current Eregion implementation and the team's system/functional/physical architecture reports.

## Chapter 15 final review

[Read the integrated final project report (PDF)](docs/course/Team8-Final-Project-Report.pdf). It includes the team's Innoslate context and drafting views, an end-to-end demonstration sequence and the verification and validation results available in this repository.

| Capstone criterion | What to inspect or demonstrate |
|---|---|
| Final model quality and cross-view consistency (§15.1) | Compare F.5, C.9 and FR-05 across the [architecture export, Fig. 7](docs/course/evidence/architecture-form.pdf#page=12), [component specification](docs/course/COMPONENT_SPECIFICATION.md) and [traceability rows](docs/traceability.md). Final project-wide Quality and Intelligence findings need a dated record from Innoslate. |
| Poster (§15.2) | Use the applicant's need for an evidence-backed resume, the two model views in the report, the cost of explicit review, the risk of unsupported claims and the recorded V&V results. Confirm the team's selected principal trade and top risk against the final trade study and risk register. |
| Live use case and boundary (§15.2) | Run the course path below. Submit a synthetic resume and posting, inspect the draft and evidence, request a revision, then try to approve the old version. Show the rejection and approve the current version. See page 2 of the report. |
| Verification and validation | [Recorded results and open acceptance trials](docs/course/CURRENT_VALIDATION.md) distinguish fixture-based checks from real-model, restart and first-time-user trials. |
| Individual and peer evidence (§15.3 and capstone criteria) | Each member selects a specific artifact for each claimed SECF level and submits their own peer and teammate assessments. |

## Chapter 13 implementation and integration

The [integrated PDF](docs/course/Team8-Final-Project-Report.pdf) includes the implementation record, action sequence, interface results, defect classification, divergence decisions and supply register. The [chapter source and evidence tables](docs/course/IMPLEMENTATION_INTEGRATION.md) identify the limits of the recorded results.

For the Windows x64 course build use CPython 3.13.7 in a new virtual environment. Run `python -m pip install -c docs/course/windows-course-constraints.txt -r requirements.txt`, then `python -m pip check`. Initialize the database and start the approved model configuration as described below. Run `python tools/scripts/course_review_demo.py` in a second terminal. The script seeds synthetic inputs and waits for human confirmation before approving the revised draft.

## Consolidated prompt log (Chapters 1–12)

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

## Course review entry points

| Required evidence | Location |
|---|---|
| Function → requirement → code → test | [docs/traceability.md](docs/traceability.md) |
| Every HTTP route, product markup button and primary command | [docs/route-table.md](docs/route-table.md) |
| C.9 / F.5.1–F.5.3 specification, ICOM, interface flows, nonfunctional allocation | [Component specification](docs/course/COMPONENT_SPECIFICATION.md) |
| Executable OpenAPI interface contract | [contracts/api-v1.yaml](contracts/api-v1.yaml) |
| Tests named by report requirement ID | [tests/test_functional_requirements.py](tests/test_functional_requirements.py) |
| Verification results and remaining live/pilot acceptance | [Current validation](docs/course/CURRENT_VALIDATION.md) |
| Original reports and Innoslate diagrams | [Evidence directory](docs/course/evidence/) |
| Earlier stakeholder baseline and demonstration | [SPEC.md](SPEC.md), [Milestone 1 README](docs/course/MILESTONE1_README.md) |
| Full Eregion setup/features | [Implementation guide](docs/IMPLEMENTATION.md) |

## Run the course path

Python 3.12+ and Node 22 are used by CI.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
# Set LLM_MODEL_ID and LLM_API_KEY in the uncommitted .env.
# Set both URLs below to your operator-approved provider base URL.
export JOB_AGENT_COURSE_PROFILE=1
export JOB_AGENT_APPROVED_MODEL_ENDPOINT=https://api.openai.com/v1
export LLM_BASE_URL=https://api.openai.com/v1
python -m alembic upgrade head
python -m uvicorn eregion.api.main:app --host 127.0.0.1 --port 8000
```

Use `/docs` to inspect the local API. `POST /runs` accepts resume text and job description, pauses with a verified draft, and exposes `POST /runs/{run_id}/review` for explicit version-bound decisions. Read `version` from `GET /runs/{run_id}` and send it as `expected_version` with the review decision; this is required in course mode. The CLI `python main.py resume.txt job.txt --thread-id course-demo-001` uses the same workflow. The full upstream UI is at `/apply`; it contains additional career-agent/Materials paths, which are classified separately in the route table. Internal `/internal/f5/*` ports expose the C.9 component contract for inspection; they are stateless and do not replace workflow persistence or human approval.

## Verify without provider calls

```bash
python -m pytest tests/test_functional_requirements.py tests/test_course_artifacts.py -q
python -m pytest -q
node --test tests/*.mjs
PYTHONPATH=backend python tools/scripts/course_artifacts.py --check
```

Offline tests inject fake models and block outside network calls. They establish deterministic behavior and contract checks, not report-level real-model latency, claim-detection accuracy or pilot usability. See the validation record for exactly what was run.

## Provenance and scope

The base is local `ethany14/Eregion-Job-Finding-Agent` commit `c4b8ffc`, including the five tracked local LinkedIn changes present when this isolated workspace was created. The original local working tree was not edited. Team8's earlier course documents and evidence are retained; obsolete upstream layout files are replaced by the current package layout. Provider credentials, browser profiles and local job databases are excluded. Existing course Git history remains the parent of this submission.

Team: Giovanni Wu, Jiayi Wang, Xiaolan Zhu, Zhiyuan Yu, Jiayu Jiang. [AI-assisted change record](docs/course/CURRENT_PROVENANCE.md) distinguishes the current work from historical evidence.
