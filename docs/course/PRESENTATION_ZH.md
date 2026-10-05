# 周三展示讲稿（2026 年 10 月 7 日）

## 开场：系统为什么存在

“我们的系统帮助求职者把真实简历和目标职位连接起来，生成有证据支撑的定制简历。求职者控制输入，也保留最终审批权。AI 提供分析和起草，系统负责检查证据、管理流程并保存决策。”

## 按 action 展示 function 如何满足 needs

| Action | 展示的功能 | 满足的需求（目前为推导，待原始基线对齐） | 展示证据 |
|---|---|---|---|
| UC.1.1 | 选择简历、保存/编辑职位输入 | N-D01 用户控制；R-D01 | 输入画面 |
| UC.1.2 | 把 JD 拆成结构化 requirement groups | N-D02 理解目标职位；R-D02 | 职位要求列表 |
| UC.1.3 | 提取原始简历证据并核对原文 | N-D03 真实性；R-D03 | 简历证据/引用 |
| UC.1.4 | 将 requirement 与 evidence 匹配，显示缺口 | N-D02/N-D03 相关性和依据；R-D04 | 匹配与缺失项 |
| UC.1.5 | 依据已知 evidence 起草定制简历 | N-D02/N-D03 有针对性且不编造；R-D05 | Materials 草稿 |
| UC.1.6 | 核查生成 claims、来源 ID 和结构 | N-D03 可信内容；R-D06 | verification 报告 |
| UC.1.7 | 呈现草稿与核验结果，等待用户 | N-D01/N-D04 控制和可追踪；R-D07 | awaiting_review |
| UC.1.8 | 用户批准，或反馈后重新修订和核验 | N-D01/N-D04 最终决策和记录；R-D08 | Approve 与批准状态 |
| X.F.4 | SQLite 保存状态和审批结果 | N-D04 可恢复；R-D09 | 同一 application/run 重新打开 |

“求职者”在图中有直接证据；“招聘方希望收到真实材料”和“维护者希望流程可恢复”是合理推导，需要与团队原有 stakeholder 表核对，不能当作已批准原文。

## 外部系统怎么配合

工作站提供用户输入、简历和决策；Public Job 提供目标职位信息；Approved LLM Service 提供模型分析；SQLite Repository 保存流程状态。职位描述用于确定目标，不能成为候选人经历的证据。

## 六项仓库要求怎么讲

1. 展示 README 的目录映射：现有代码模块对应系统角色和 action。
2. 打开 CONTEXT：说明系统边界、外部交换和 OpsCon 来源状态。
3. 现场走完整 UI 闭环；提交真实截图。Analyze fit 只能覆盖前半段。
4. 打开 SPEC：展示 action → function → need → requirement → code → acceptance 的一行追踪。
5. 打开 PROMPT_PROVENANCE：展示本次记录和注明“重构示例”的总结 prompt。
6. 展示其中 R-D03/R-D08 的限定 prompt：一次只针对明确 requirement、限定文件和验收条件。

## 必须诚实说明的限制

已提供图没有完整的 approved needs/requirements/OpsCon；暂定编号需替换。代码先处理简历证据再处理职位，与图的 UC.1.2/1.3 顺序有差异，需模型负责人决定是否允许交换。历史聊天未提供，不能声称重建了全部开发 provenance。UI 截图和实测结果必须在执行后补入。
