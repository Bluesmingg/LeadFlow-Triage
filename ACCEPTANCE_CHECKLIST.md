# Acceptance Checklist

## 项目信息

- Client:
- Workflow:
- Owner:
- Tools involved:
- Delivery date:

## 验收项

- [ ] Trigger 能在约定场景下启动。
- [ ] 所有必填输入字段已校验。
- [ ] 正常样例能产生预期输出。
- [ ] 缺失字段会进入错误处理或人工确认。
- [ ] 重复数据不会造成重复发送、重复创建或重复计费。
- [ ] 高风险动作有人工确认点。
- [ ] 执行日志可查看。
- [ ] 失败通知能到达负责人。
- [ ] 客户知道如何暂停/关闭 workflow。
- [ ] 客户知道如何手动重跑。
- [ ] 没有把 token、账号密码或敏感配置写进报告。
- [ ] Runbook 可让客户或下一位维护者接手。

## 验收样例

| Case | Input | Expected output | Actual output | Pass |
| --- | --- | --- | --- | --- |
| Happy path | | | | |
| Missing field | | | | |
| Duplicate | | | | |
| Invalid format | | | | |
| Tool unavailable | | | | |

## Sign-off

客户确认：

- 交付物已收到。
- 样例流程已通过。
- 已了解限制和人工确认点。
- 已了解如何暂停 workflow。
