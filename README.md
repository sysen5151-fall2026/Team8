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
