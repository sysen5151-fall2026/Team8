# 周三展示讲稿（2026 年 10 月 7 日）

## 开场：系统为什么存在

“我们的系统帮助求职者把真实简历和目标职位连接起来，生成有证据支撑的定制简历。求职者控制输入，也保留最终审批权。AI 提供分析和起草，系统负责检查证据、管理流程并保存决策。”

## 按 action 展示 function 如何满足 needs

| Action | 展示的功能 | 满足的需求（来自报告正式编号） | 展示证据 |
|---|---|---|---|
| UC.1.1 | 选择简历、保存/编辑职位输入 | SN-01/SR-01 个性化；SN-03/SR-03 用户控制 | 输入画面 |
| UC.1.2 | 把 JD 拆成结构化 requirement groups | SN-01/SR-01 个性化；SN-02/SR-02 可解释依据 | 职位要求列表 |
| UC.1.3 | 提取原始简历证据并核对原文 | SN-02/SR-02 证据和不确定性 | 简历证据/引用 |
| UC.1.4 | 将 requirement 与 evidence 匹配，显示缺口 | SN-01/SR-01；SN-02/SR-02 | 匹配与缺失项 |
| UC.1.5 | 依据已知 evidence 起草定制简历 | SN-01/SR-01；支持 SN-02/SR-02 | Materials 草稿 |
| UC.1.6 | 核查生成 claims、来源 ID 和结构 | SN-02/SR-02；贡献 SN-13/SR-13 | verification 报告 |
| UC.1.7 | 呈现草稿与核验结果，等待用户 | SN-03/SR-03；支持 SN-02/SR-02 | awaiting_review |
| UC.1.8 | 用户批准，或反馈后重新修订和核验 | SN-03/SR-03 用户审批 | Approve 与批准状态 |
| X.F.4 | SQLite 保存状态和审批结果 | 支持 SN-09/SR-09 平台可支持性 | 同一 application/run 重新打开 |

报告的 ST01 是学生/应届毕业生，是演示的主要 stakeholder；ST02 是职业服务机构；ST03 是 sponsor；ST04 是开发/安全/运维团队；ST05 是外部提供方；ST06 是 assurance reviewers。不要新增招聘方作为正式基线 stakeholder。

## 外部系统怎么配合

工作站提供用户输入、简历和决策；Public Job 提供目标职位信息；Approved LLM Service 提供模型分析；SQLite Repository 保存流程状态。职位描述用于确定目标，不能成为候选人经历的证据。

## 六项仓库要求怎么讲

1. 展示 README 的目录映射：现有代码模块对应系统角色和 action。
2. 打开 CONTEXT：说明系统边界、外部交换和 OpsCon 来源状态。
3. 现场走完整 UI 闭环；提交真实截图。Analyze fit 只能覆盖前半段。
4. 打开 SPEC：展示 action → function → need → requirement → code → acceptance 的一行追踪。
5. 打开 PROMPT_PROVENANCE：展示本次记录和注明“重构示例”的总结 prompt。
6. 展示其中 SR-02/SR-03 的限定 prompt：一次只针对明确 requirement、限定文件和验收条件。

## 必须诚实说明的限制

UI 主路径主要展示 SR-01 个性化、SR-02 证据和不确定性、SR-03 用户控制；它不能证明全部 14 项。SR-04 需要安全隐私验证，SR-06 需要 pilot findings，SR-08 需要项目 scope/cost/schedule/risk 和 variance 决策记录，SR-10 需要批准的基线变更记录，SR-13 还需公平性和可访问性证据。

报告已有 OpsCon 和 SN/SR 表；正式签字审批记录没有提供。Figure 17 把 SR-08 连到 X.F.4，但保存运行状态并不足以证明项目交付控制。图与代码 UC.1.2/1.3 顺序仍需团队确认。Mission 报告的初始 skeleton 是 all-stub，当前代码属于后续增量。历史聊天未提供，不能声称重建了全部开发 provenance。真实 UI 截图已于 10 月 5 日保存，见 [截图与讲解顺序](evidence/ui/README.md)。简历条目已批准并经进程重启验证；整包仍等待 cover letter。

讲稿主线：ST01 → SN-01/02/03 → SR-01/02/03 → UC.1.1–1.8 → UI/测试证据。业务成功指标为人工审查的 unsupported claim rate，目前没有阈值或实测值；模型显示 Verified 和自动化测试通过不能替代该指标。


演讲可以直接按截图目录的五步走：用户输入 → 匹配/证据 → Verified 草稿 → Approved → 重启恢复。对应 SR-01 个性化、SR-02 证据与不确定性、SR-03 用户控制。该演示不证明全部 SR 已满足。
