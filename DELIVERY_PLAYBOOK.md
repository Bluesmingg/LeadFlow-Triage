# Delivery Playbook

## Phase 0: Scope Lock

目标：把需求压成一个 workflow。

产出：
- Workflow name。
- Trigger。
- Inputs。
- Processing steps。
- Outputs。
- Human approval points。
- Failure handling。
- Acceptance criteria。

## Phase 1: Bottleneck Audit

目标：找出 3 个可自动化点，只实现其中 1 个 quick win。

产出：
- Top 3 bottlenecks。
- 推荐实现第一个的原因。
- 不做另外两个的原因。

## Phase 2: Build

可用实现方式：
- n8n/Make/Zapier workflow。
- Google Apps Script。
- Python/Node script。
- CSV/Sheet based report generator。
- Lightweight dashboard。
- OpenClaw/Codex generated runbook and test pack。

必须包含：
- Retry 或失败重跑说明。
- Error notification。
- Logging。
- Manual approval where needed。
- No-secret handoff。

## Phase 3: Test

至少测试：
- Happy path。
- Missing field。
- Duplicate input。
- Invalid format。
- API/tool unavailable。
- Human rejection path。

## Phase 4: Handoff

交付：
- Workflow file/link。
- Runbook。
- Test log。
- Known limitations。
- Rollback/disable steps。
- Maintenance recommendation。

## 内部验收口径

如果客户把同样的 5 条样例输入重新跑一遍，输出应该稳定、可解释，并且失败路径不会静默吞掉问题。
