---
title: 控制沙箱可以访问的内容
description: 将您账户的网络策略附加到新沙箱，读取服务强制执行的策略，并查看它允许或阻止了哪些目标。
---

# 控制沙箱可以访问的内容

控制代理或命令可以访问哪些目标。沙箱的有效策略将账户规则与附加到它的策略结合起来。

您需要一个[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)、托管镜像以及来自您账户的策略 ID。在控制台或使用[管理网络策略](/ai/sandboxes-api/cookbook/manage-network-policies)创建策略。

## 在创建时附加策略 {#1-attach-policies-at-creation}

创建沙箱时传递策略 ID。示例等待沙箱运行并返回其句柄。

附加引用现有策略；它们不包含策略定义。将 ID 与显示名称区分开。附加的策略与账户策略一起限制访问，因此它们不能授予您的账户拒绝的访问权限。

包括工作负载需要的每个目标，包括其模型提供商和包仓库。Kit 的网络要求不会覆盖账户限制。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const sandbox = await client.create(
  { displayName: name, image, network: { policyIds } },
  { timeoutMs: 300_000, idempotencyKey: requestId },
);
return sandbox.waitUntilRunning();
```

<details>
<summary>完整 TypeScript 示例：netpolicy/reference.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function createWithPolicyIds(
  client: Sandboxes,
  name: string,
  image: string,
  policyIds: string[],
  requestId: string,
) {
  const sandbox = await client.create(
    { displayName: name, image, network: { policyIds } },
    { timeoutMs: 300_000, idempotencyKey: requestId },
  );
  return sandbox.waitUntilRunning();
}
```

</details>

</TabItem>

</Tabs>

## 检查生效的规则 {#2-inspect-the-rules-in-force}

在排查应用程序超时之前读取沙箱的有效策略。结果包括组合的允许和拒绝规则、它们的来源以及精确的策略表示。

有效视图是"这个沙箱能访问 api.anthropic.com 吗？"等问题的有用起点。检查默认模式以及匹配规则。默认拒绝策略需要对目标的显式允许。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.networkPolicies.get();
```

<details>
<summary>完整 TypeScript 示例：netpolicy/effective.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function getNetworkPolicies(sandbox: Sandbox) {
  return sandbox.networkPolicies.get();
}
```

</details>

</TabItem>

</Tabs>

## 检查允许和阻止的流量 {#3-check-allowed-and-blocked-traffic}

列出沙箱的策略日志条目，使用 `domain=network` 选择网络决策。示例跟随分页并返回所有匹配的条目。

使用每个条目的目标、决策、原因和计数来识别被阻止的依赖项。空结果意味着没有返回匹配的条目；它不能证明目标是可达的。日志记录最近的活动，不是永久的审计历史。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.networkPolicies.logs.all({ filter }).collect();
```

<details>
<summary>完整 TypeScript 示例：netpolicy/logs.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function listPolicyLogEntries(
  client: Sandboxes,
  sandboxName: string,
  filter: string,
) {
  const sandbox = await client.get(sandboxName);
  return sandbox.networkPolicies.logs.all({ filter }).collect();
}
```

</details>

</TabItem>

</Tabs>
