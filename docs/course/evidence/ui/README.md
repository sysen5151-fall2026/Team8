# 真实 UI 演示截图与证据

2026-10-05，使用现有项目在 `http://127.0.0.1:8001/app` 运行独立演示数据库。简历和职位均为合成数据；模型调用真实执行，没有使用模型 stub。原始浏览器截图未改图。

| 截图 | 操作 / 观察结果 | Action | Need / Requirement |
|---|---|---|---|
| [00-resume.jpg](00-resume.jpg) | Settings：上传合成简历 | X.F.5 / UC.1.1 | SN-01 / SR-01 |
| [01-inputs.jpg](01-inputs.jpg) | 填写目标岗位与职位描述 | X.F.1–2 / UC.1.1 | SN-01 / SR-01 |
| [01b-saved-job.jpg](01b-saved-job.jpg) | 岗位保存后的工作区 | UC.1.1 | SN-03 / SR-03 |
| [02-match-score.jpg](02-match-score.jpg) | 真实模型分析结果：89% | UC.1.2–1.4 | SN-01–02 / SR-01–02 |
| [02-match.jpg](02-match.jpg) | 匹配报告与待用户确认事项 | UC.1.2–1.4 | SN-02 / SR-02 |
| [02c-career-evidence.jpg](02c-career-evidence.jpg) | 从简历导入的原文证据 | UC.1.3 | SN-02 / SR-02 |
| [03-draft-verification.jpg](03-draft-verification.jpg) | 生成简历：Verified、等待审阅 | UC.1.5–1.7 | SN-01–02 / SR-01–02 |
| [03b-tailored-draft.jpg](03b-tailored-draft.jpg) | 真实 UI 中打开定制草稿 | UC.1.5–1.7 | SN-01–02 / SR-01–02 |
| [04-approved.jpg](04-approved.jpg) | 点击 Approve 后简历条目 Approved，版本 6 | UC.1.8 | SN-03 / SR-03 |
| [05-reopened.jpg](05-reopened.jpg) | 重启服务后同一条目仍 Approved，版本 6 | X.F.4 | SN-03 / SR-03 |

## 演讲推荐顺序

输入 → 匹配与证据 → 核验草稿 → 用户批准 → 重启后恢复。说明这证明一个简历端到端路径，不代表全部 stakeholder requirements 已通过验证。

![用户输入](01-inputs.jpg)

![证据与不确定性](02-match.jpg)

![等待审阅且核验通过](03-draft-verification.jpg)

![用户批准](04-approved.jpg)

![重启后恢复](05-reopened.jpg)

## 运行身份与边界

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

## 补充可审查资料

[合成输入简历](demo-resume.pdf)、[合成岗位](demo-job.txt)、[应用导出的定制简历](tailored-resume.pdf)、[导出 PDF 的渲染预览](03c-exported-resume.png)。PNG 是 PDF 渲染，不是浏览器截图。`02b-resume-evidence.jpg` 是补充的简历分析视图。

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
