# Live UI demonstration screenshots and evidence

On October 5, 2026, the existing application ran at `http://127.0.0.1:8001/app` with an isolated demonstration database. Resume and job inputs were synthetic. Model calls were live, without model stubs. Original browser screenshots are unedited.

| Screenshot | Action / observed result | Action | Need / Requirement |
|---|---|---|---|
| [00-resume.jpg](00-resume.jpg) | Settings: upload a synthetic resume | X.F.5 / UC.1.1 | SN-01 / SR-01 |
| [01-inputs.jpg](01-inputs.jpg) | Enter the target role and job description | X.F.1–2 / UC.1.1 | SN-01 / SR-01 |
| [01b-saved-job.jpg](01b-saved-job.jpg) | Workspace after saving the job | UC.1.1 | SN-03 / SR-03 |
| [02-match-score.jpg](02-match-score.jpg) | Live model analysis: 89% match score | UC.1.2–1.4 | SN-01–02 / SR-01–02 |
| [02-match.jpg](02-match.jpg) | Match report and items requiring user confirmation | UC.1.2–1.4 | SN-02 / SR-02 |
| [02c-career-evidence.jpg](02c-career-evidence.jpg) | Original evidence imported from the resume | UC.1.3 | SN-02 / SR-02 |
| [03-draft-verification.jpg](03-draft-verification.jpg) | Generated resume: Verified and awaiting review | UC.1.5–1.7 | SN-01–02 / SR-01–02 |
| [03b-tailored-draft.jpg](03b-tailored-draft.jpg) | Open the tailored draft in the live UI | UC.1.5–1.7 | SN-01–02 / SR-01–02 |
| [04-approved.jpg](04-approved.jpg) | Resume item Approved, version 6, after selecting Approve | UC.1.8 | SN-03 / SR-03 |
| [05-reopened.jpg](05-reopened.jpg) | Same item remains Approved, version 6, after server restart | X.F.4 | SN-03 / SR-03 |

## Recommended demonstration sequence

Inputs → matching and evidence → verified draft → user approval → recovery after restart. This demonstrates one end-to-end resume path; it does not establish acceptance of every stakeholder requirement.

![User-controlled inputs](01-inputs.jpg)

![Evidence and uncertainty](02-match.jpg)

![Verified and awaiting review](03-draft-verification.jpg)

![User approval](04-approved.jpg)

![Recovery after restart](05-reopened.jpg)

## Run identifiers and scope

- Source application baseline: `b263727ddf51d3ab2ecff45c80fc598210c96baa`; documentation baseline: `e2faa8a`; this capture also includes the scoped form-reset/cache fix in `web_app/app.js` and `web_app/index.html`.
- Model: `gemini-3.7-flash`; configured provider host: `generativelanguage.googleapis.com`. Secrets are not included.
- Application: `8cfc4eee-13a5-492b-b409-3abdc8aa229a`
- Job: `4171a530-b049-4a94-8131-cc0b9dbd930b`
- Pack: `9f059a8d-8e2e-4e6c-a36a-ee4836785c32`
- Tailored-resume item: `d36da260-b46e-4491-864a-7c45687da9f9`
- Resume item: approved, version 6; verification passed with no issues. Pack remains `awaiting_review` because its required cover letter was not generated. No application was submitted.
- Analysis identifies Kubernetes as missing and work authorization as requiring user confirmation. A model match score is not a stakeholder acceptance result.
- Approval persisted before the UI immediately refreshed; Materials was reopened to display the saved result. Restart then confirmed SQLite recovery.
- Draft UI exposes structured metadata and clips long content in a scrollable area; this is the actual current UI.

## Additional reviewable evidence

[Synthetic input resume](demo-resume.pdf), [synthetic job](demo-job.txt), [application-exported tailored resume](tailored-resume.pdf), and [rendered PDF preview](03c-exported-resume.png). The PNG is a PDF rendering, not a browser screenshot. `02b-resume-evidence.jpg` is a supplementary resume-analysis view.

API evidence: [application](application.json), [analysis](analysis-artifacts.json), [pack after approval](pack-after-approval.json), [events](pack-events.json), [claim evidence](claim-evidence.json), [item versions](item-versions.json). These exports refer only to the synthetic demo.

## Capture timestamps and integrity

Timestamps below are local file modification times at capture (America/New_York). SHA-256 identifies the submitted files.

| File | Capture time | SHA-256 |
|---|---|---|
| 00-resume.jpg | 2026-10-05T18:33:39-04:00 | `054cbeb073bf65b80339c1b4f98115f4c1e0c05a47ce2063eb033e6ab8b00e9a` |
| 01-inputs.jpg | 2026-10-05T18:33:53-04:00 | `95bc1353f0377dae1177429b58e63c296f0e1d3265817144e3d2305ae35ecffa` |
| 01b-saved-job.jpg | 2026-10-05T18:35:07-04:00 | `7a9d6aecc3b47381095b88e7b45da887a3dacd0f336823df71a08705316bdcaa` |
| 02-match-score.jpg | 2026-10-05T18:35:36-04:00 | `38eb850805a14abbcb9adb5a56be859827f8bb3f0814ed0a84706075aada4f3e` |
| 02-match.jpg | 2026-10-05T18:35:47-04:00 | `9965cb449109f7f1b5e83753b8dbc419f0c9a08c73b2996dec5c0c046779d989` |
| 02b-resume-evidence.jpg | 2026-10-05T18:35:56-04:00 | `7c8e5d3f8d854e3db7bee0e0846c95adac42a06faed762cf1369830f472994f3` |
| 02c-career-evidence.jpg | 2026-10-05T18:36:05-04:00 | `befc84bb9fe3f53dba78d74d8542413de49bc7d089aaa93189eab084aa88f634` |
| 03-draft-verification.jpg | 2026-10-05T18:36:58-04:00 | `3e0a7569770adf0016f727d9c5e49b47bdb247cb6375d87e55df2201fd435ae4` |
| 03b-tailored-draft.jpg | 2026-10-05T18:36:58-04:00 | `8c8e06cf459e04154ed7e2a48360071e10f9c03cd93bf80917af3e29b372f8d9` |
| 04-approved.jpg | 2026-10-05T18:37:47-04:00 | `ee29bae81992324d44c236476b9bffbf1a1c127543cf5c78f2b85222b46c723a` |
| 05-reopened.jpg | 2026-10-05T18:38:40-04:00 | `ee29bae81992324d44c236476b9bffbf1a1c127543cf5c78f2b85222b46c723a` |
