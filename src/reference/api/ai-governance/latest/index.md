---
title: AI Governance API 1
description: AI Governance HTTP API reference, version 1.
---

# AI Governance API 1

HTTP+JSON API for managing Docker governance policies and rules.

**Resource model.** An organization owns one or more policies. Each policy
contains a list of rules grouped into a single domain: either `network` or
`filesystem`. A policy's domain is derived from its rule actions; mixing
domains within a single policy is not permitted.

**Lifecycle.** Create a policy with CreatePolicy, then add rules with
CreateRule. Rules can be updated in place with UpdateRule or removed with
DeleteRule. Deleting all rules does not delete the policy itself.

**Rule evaluation.** All rules in a policy are tested against every request.
`deny` always wins: if any rule matches with `decision: deny`, the request
is denied regardless of any `allow` rules.

**Enforcement.** Organization policies take precedence over local sandbox
policies and cannot be overridden by individual users.

**Propagation.** Policy changes take up to five minutes to reach developer
machines after being written.

See the [AI Governance documentation](https://docs.docker.com/ai/sandboxes/governance/)
for product documentation.

## Servers

- `https://hub.docker.com/v2`

## Operations

Full request and response details are on [docs.docker.com](/reference/api/ai-governance/latest/).

### policies

| Method | Path | Summary |
|--------|------|---------|
| `GET` | `/orgs/{org_name}/governance/policies` | [List policies](https://docs.docker.com/reference/api/ai-governance/latest/operations/listPolicies/) |
| `POST` | `/orgs/{org_name}/governance/policies` | [Create policy](https://docs.docker.com/reference/api/ai-governance/latest/operations/createPolicy/) |
| `GET` | `/orgs/{org_name}/governance/policies/{policy_id}` | [Get policy](https://docs.docker.com/reference/api/ai-governance/latest/operations/getPolicy/) |
| `DELETE` | `/orgs/{org_name}/governance/policies/{policy_id}` | [Delete policy](https://docs.docker.com/reference/api/ai-governance/latest/operations/deletePolicy/) |
| `PATCH` | `/orgs/{org_name}/governance/policies/{policy_id}` | [Update policy](https://docs.docker.com/reference/api/ai-governance/latest/operations/updatePolicy/) |

### rules

| Method | Path | Summary |
|--------|------|---------|
| `POST` | `/orgs/{org_name}/governance/policies/{policy_id}/rules` | [Create rule](https://docs.docker.com/reference/api/ai-governance/latest/operations/createRule/) |
| `DELETE` | `/orgs/{org_name}/governance/policies/{policy_id}/rules/{rule_id}` | [Delete rule](https://docs.docker.com/reference/api/ai-governance/latest/operations/deleteRule/) |
| `PATCH` | `/orgs/{org_name}/governance/policies/{policy_id}/rules/{rule_id}` | [Update rule](https://docs.docker.com/reference/api/ai-governance/latest/operations/updateRule/) |
