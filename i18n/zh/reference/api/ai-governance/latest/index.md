---
title: AI 治理 API 1
description: AI 治理 HTTP API 参考，版本 1。
---

# AI 治理 API 1

用于管理 Docker 治理策略和规则的 HTTP+JSON API。

**资源模型。** 组织拥有一个或多个策略。每个策略包含分组到单个域中的规则列表：
`network` 或 `filesystem`。策略的域从其规则操作派生；不允许在单个策略中混合域。

**生命周期。** 使用 CreatePolicy 创建策略，然后使用 CreateRule 添加规则。
可以使用 UpdateRule 就地更新规则，或使用 DeleteRule 删除规则。删除所有规则不会
删除策略本身。

**规则评估。** 策略中的所有规则都会针对每个请求进行测试。`deny` 始终获胜：
如果任何规则与 `decision: deny` 匹配，则无论任何 `allow` 规则如何，都会拒绝该请求。

**强制执行。** 组织策略优先于本地沙箱策略，并且不能被个别用户覆盖。

**传播。** 策略更改在写入后需要最多五分钟才能到达开发人员机器。

有关产品文档，请参阅 [AI 治理文档](https://docs.docker.com/ai/sandboxes/governance/)。

## 服务器

- `https://hub.docker.com/v2`

## 操作

完整的请求和响应详细信息请参见 [docs.docker.com](/reference/api/ai-governance/latest/)。

### policies

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/orgs/{org_name}/governance/policies` | [列出策略](https://docs.docker.com/reference/api/ai-governance/latest/operations/listPolicies/) |
| `POST` | `/orgs/{org_name}/governance/policies` | [创建策略](https://docs.docker.com/reference/api/ai-governance/latest/operations/createPolicy/) |
| `GET` | `/orgs/{org_name}/governance/policies/{policy_id}` | [获取策略](https://docs.docker.com/reference/api/ai-governance/latest/operations/getPolicy/) |
| `DELETE` | `/orgs/{org_name}/governance/policies/{policy_id}` | [删除策略](https://docs.docker.com/reference/api/ai-governance/latest/operations/deletePolicy/) |
| `PATCH` | `/orgs/{org_name}/governance/policies/{policy_id}` | [更新策略](https://docs.docker.com/reference/api/ai-governance/latest/operations/updatePolicy/) |

### rules

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `POST` | `/orgs/{org_name}/governance/policies/{policy_id}/rules` | [创建规则](https://docs.docker.com/reference/api/ai-governance/latest/operations/createRule/) |
| `DELETE` | `/orgs/{org_name}/governance/policies/{policy_id}/rules/{rule_id}` | [删除规则](https://docs.docker.com/reference/api/ai-governance/latest/operations/deleteRule/) |
| `PATCH` | `/orgs/{org_name}/governance/policies/{policy_id}/rules/{rule_id}` | [更新规则](https://docs.docker.com/reference/api/ai-governance/latest/operations/updateRule/) |
