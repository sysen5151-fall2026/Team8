# SYSEN 5151 Team 8 — JobHunterAgent

Shared course repository for SYSEN 5151 Team 8.

A local career agent that turns a user-controlled resume and a public job posting into an evidence-grounded tailored resume for human approval.

## Team Members

- Giovanni Wu
- Xiaolan Zhu
- Jiayi Wang
- Zhiyuan Yu
- Jiayu Jiang (listed in the October 1 stakeholder report)

## Intended Product

JobHunter AI: evidence-grounded resume tailoring with verification and explicit user approval, as defined in the team mission and stakeholder reports.

## Milestone 1 review entry points

| Review evidence | File |
|---|---|
| Mission, system boundary, OpsCon, external systems | [System context](docs/course/CONTEXT.md) |
| Needs → requirements → UC actions → code → acceptance | [SPEC.md](SPEC.md) |
| One primary end-to-end path and real UI execution | [Walking skeleton](docs/course/WALKING_SKELETON.md) |
| Real UI screenshots, run IDs and capture metadata | [Screenshot gallery](docs/course/evidence/ui/README.md) |
| Wednesday, October 7 presentation and function/need mapping | [Presentation notes](docs/course/PRESENTATION_ZH.md) |
| GenAI history boundaries and constrained prompt examples | [Prompt/provenance log](docs/course/PROMPT_PROVENANCE.md) |
| Completion criteria and remaining evidence | [Milestone checklist](docs/course/MILESTONE_CHECKLIST.md) |
| Setup, architecture, APIs and development policy | [Implementation guide](docs/IMPLEMENTATION.md) |

**Baseline sources:** the two team reports are retained under `docs/course/evidence/`. SPEC.md uses their ST01–ST06, SN-01–SN-14 and SR-01–SR-14 identifiers. Operational context follows Mission report section 3.2. Report approval/sign-off and complete stakeholder validation are separate from having a documented baseline. See SPEC for known model/implementation differences.

## Repository structure follows the system

- `web_app/`, `chrome_extension/`: Job Seeker Workstation interfaces (X.F.1/X.F.5/UC.1.8).
- `api/`: user-input, workflow and review contracts (UC.1.1/UC.1.7).
- `custom_agent/`: active resume workflow and approval transitions (UC.1.1–UC.1.8).
- `job_agent/`: shared schemas, evidence normalization, constrained model prompts and claim checks (UC.1.2–UC.1.6).
- `agent_runtime/`: application packs, evidence, workspaces and extended agent capabilities.
- `migrations/`: SQLite state schema (X.F.4); `tests/` and `evals/`: acceptance evidence.
- `docs/course/`: model-to-product traceability and course review evidence.

No generated starter replaces the existing implementation. Extended interviews, learning, skills and MCP are outside the primary Milestone 1 demo path.

## Run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
# Configure LLM_MODEL_ID and LLM_API_KEY in an uncommitted .env.
python -m alembic upgrade head
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000
```

Open `http://localhost:8000/app`; upload a selectable-text PDF in Settings, save a job, analyze fit, then generate and review a tailored resume in Materials. See the implementation guide for provider configuration and limitations.

For offline workflow verification, use the exact commands in [Walking skeleton](docs/course/WALKING_SKELETON.md). These use scripted models and do not establish real-model quality or prove the live UI was demonstrated.

## Origin and transfer

Implementation imported locally from `ethany14/JobHunterAgent`, source commit `b263727` (full SHA recorded in provenance). Existing Git history is retained. Team repository: https://github.com/sysen5151-fall2026/Team8. The implementation history and previous personal Team8 repository history are retained. The course repository history must be merged before manual publication to this corrected target.
