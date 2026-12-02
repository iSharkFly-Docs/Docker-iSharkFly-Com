---
title: 管理网络策略
description: 通过 SDK 创建、读取、更新和删除个人网络策略。
---

# 管理网络策略

在您的 Docker 账户中创建可重用的网络策略，然后在创建沙箱时附加其 ID。SDK 的治理集合使用与沙箱客户端相同的 Docker 身份验证。

从[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)开始。这些方法管理您的个人策略，而不是组织范围的管理。

## 管理策略的生命周期 {#1-manage-a-policy-s-lifetime}

示例创建策略，列出可用策略，读取新策略，并替换其定义。它在清理中尝试删除临时策略，包括在后续步骤失败时。检查清理错误；取消的请求可能会留下策略。

使用 SDK 的策略输入类型提供策略定义和替换。包括您的工作负载需要的目标。对于默认拒绝策略，显式允许代理的模型提供商和任何所需的包仓库。

在策略和其替换上都设置 `status: 'POLICY_STATUS_ACTIVE'`。尽管 SDK 类型使此字段可选，但服务会拒绝省略或其他值并返回 `unimplemented`。

更新替换定义而不是追加规则。在决定保留什么之前读取现有策略。个人策略变更不会自动重放，因此在不确定的结果后检查当前状态后再重试。

这是一个一次性策略管理示例：当函数完成时返回的策略 ID 已被删除。要为实际工作负载保留策略，请删除该演示清理并将其 ID 与您的应用程序配置一起存储。按照[控制沙箱可以访问的内容](/ai/sandboxes-api/cookbook/control-what-a-sandbox-can-reach)附加它并检查强制执行的规则。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const created = await client.governance.policies.create(policy);
try {
  const listed = await client.governance.policies.list();
  const current = await client.governance.policies.get(created.id);
  const updated = await client.governance.policies.update(
    created.id,
    replacement,
  );
  return { listed, current, updated };
} finally {
  await client.governance.policies.delete(created.id);
}
```

<details>
<summary>完整 TypeScript 示例：policies/manage.ts</summary>

```typescript
import type { GovernancePolicyInput, Sandboxes } from '@docker/sandboxes';

export async function managePolicy(
  client: Sandboxes,
  policy: GovernancePolicyInput,
  replacement: GovernancePolicyInput,
) {
  const created = await client.governance.policies.create(policy);
  try {
    const listed = await client.governance.policies.list();
    const current = await client.governance.policies.get(created.id);
    const updated = await client.governance.policies.update(
      created.id,
      replacement,
    );
    return { listed, current, updated };
  } finally {
    await client.governance.policies.delete(created.id);
  }
}
```

</details>

</TabItem>

</Tabs>
