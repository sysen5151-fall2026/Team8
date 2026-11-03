# Current verification record — 2026-11-03

Environment: macOS desktop sandbox, Python 3.12.14, Node 22-compatible bundled runtime; FastAPI 0.142.2, Pydantic 2.13.5, MCP 2.3.0. Tests ran against the isolated workspace's `backend` and `tools` paths using an existing Python environment. No `.env`, provider key, candidate database or browser profile was copied. The original source's tracked working-tree diff was compared byte-for-byte with the initial snapshot and was unchanged.

## Executed checks

| Check | Observed result |
|---|---|
| Final focused regression: requirement-ID tests, artifact parity, model contract, analysis workflow/state, HTTP API, persistence, CLI, retained LinkedIn changes | **145 passed** in 8.99s |
| Browser-side JavaScript tests (`node --test tests/*.mjs`) | **30 passed**, zero failures |
| Generated contracts / route inventory | `course_artifacts.py --check` and artifact tests passed |
| Full Python suite during integration (`python -m pytest -q`) | **2,926 passed, 267 skipped, 4 failed, 4 setup errors**, plus 4 subtests passed; 864.58s |
| Whitespace and staged-content audit | `git diff --cached --check` passed after marking PDF/image evidence binary |

The full-suite result is not reported as a clean pass. Its four failures were `tests/test_run_guard.py` process-cleanup/deadline scenarios: the restricted environment denied process enumeration, descendant lists were empty, and subprocess pipe completion timed out after 110 seconds. The four setup errors were `test_auto_apply_review_fixes.py::ChromeChecks`: Chrome exited with SIGABRT and process cleanup returned EPERM. No assertion from the course component failed in that run. Remaining skipped tests largely require explicit live/browser opt-in. The final 145-test run occurred after the last code changes, including public review-version enforcement. GitHub's `course` job repeats the core course/API/workflow subset on Ubuntu; full Python/JavaScript and Windows browser jobs remain separate.

## What the course tests establish

- FR-01–FR-08 have named, report-quoted behavioral examples with fake dependencies.
- CR-01–CR-10 have explicit typed input/output, template, revision, correlation and endpoint checks.
- Twenty out-of-order model results associate by request/run/version, never arrival order.
- Twenty recovered contexts and twenty versioned revision messages retain their required fields.
- Invalid/unknown evidence references, missing template sections and mismatched results are rejected.
- Request-correlation metadata reaches the shared structured-model transport.
- Captured mock HTTP traffic shows only approved inference endpoints receive content, for synchronous and asynchronous clients; redirects are not followed.
- An explicit course profile fails closed if the approved endpoint is absent or mismatched.
- Course HTTP review requires the displayed version and rejects stale decisions.
- Controlled elapsed-time checks include complete C.9 processing and record whether 90 seconds is exceeded. Stateless result-only integration reports null elapsed/budget values rather than claiming a timed success.
- Generated route/contract checks detect drift between the implemented app and committed artifacts.

## Acceptance still requiring empirical evidence

These are report verification activities, not claims that more code alone can close them:

1. SYS-NF-01: two reviewers label 100 claims over 20 synthetic cases; verify ≥95% recall and ≤10% false flags.
2. SYS-NF-03: perform 20 complete service-process restart trials after acknowledged approval and compare item/version/decision/state. Context round trips and database reopen tests are narrower evidence.
3. CR-07/CR-08: perform the report's full template and applicable-instruction case matrix against real model output. Scripted fixtures verify the contract and routing, not natural-language revision quality for every instruction.
4. CR-09 / SYS-NF-04: measure 20 real-provider runs on a documented machine, with one active run, selectable-text resume ≤5 pages/5 MB and job description ≤10,000 characters. Record C.9 ≤90s and system ≤120s separately; each requires at least 18/20.
5. SYS-NF-05: observe five consenting first-time pilot users; at least four must find supporting evidence and record a decision within five minutes without help.
6. Team/instructor baseline sign-off and updates in the actual Innoslate workspace remain human/model-owner activities. This submission supplies source-grounded code crosswalks and preserves exported diagrams.

The shared model endpoint restriction covers the documented course path. Arbitrary browser plugins, independently implemented provider clients and a local administrator are not covered by that transport proof. The application remains a trusted single-user local service.
