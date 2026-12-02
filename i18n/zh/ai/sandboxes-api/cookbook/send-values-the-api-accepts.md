---
title: 发送 API 接受的值
description: 构建持续时间、计数和标志含义符合您意图的创建请求，然后读取服务确定的值。
---

# 发送 API 接受的值

构建 SDK 选项时不要混淆省略的值与显式 false 或零。对于由服务选择默认值的设置，这很重要。

从[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)开始。使用 SDK 导出的选项类型，以便您的编辑器可以显示支持的输入。

## 构建创建选项 {#1-construct-creation-options}

使用 SDK 要求的持续时间单位提供镜像源和生命周期设置。示例接受秒并在边界处转换它们。

此示例使用托管镜像，它提供其资源默认值。对于仓库镜像，请使用镜像引用选项并提供支持的 CPU 和内存组合。

当您想要服务默认值时，保留可选布尔值的缺失。显式 false 是一个选择，不是缺失的值。在构建请求之前验证用户提供的值。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return {
  displayName: name,
  image,
  platform,
  lifecycle: { timeoutMs: lifeSeconds * 1_000, autoResume },
};
```

<details>
<summary>完整 TypeScript 示例：values/build.ts</summary>

```typescript
import type { ClientCreateOptions, Sandboxes } from '@docker/sandboxes';

export function createRequest(
  name: string,
  image: string,
  lifeSeconds: number,
  platform: ClientCreateOptions['platform'],
  autoResume: boolean | undefined,
): ClientCreateOptions {
  return {
    displayName: name,
    image,
    platform,
    lifecycle: { timeoutMs: lifeSeconds * 1_000, autoResume },
  };
}

export async function sendCreate(
  client: Sandboxes,
  request: ClientCreateOptions,
) {
  const sandbox = await client.create(request, { timeoutMs: 300_000 });
  return sandbox.waitUntilRunning();
}
```

</details>

</TabItem>

</Tabs>

## 读取有效值 {#2-read-the-effective-values}

获取沙箱并检查报告的平台、资源和过期时间。这些描述服务记录的内容，可能与省略或默认的输入值不同。

保留语言的原生数值和持续时间表示。避免仅为了显示或序列化而将大整数通过浮点类型转换。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return {
  expiresAt: sandbox.effectiveFeatures?.timeouts?.expiresAt,
  platform: sandbox.core.platform,
  cpus: sandbox.core.resources?.cpus ?? undefined,
};
```

<details>
<summary>完整 TypeScript 示例：values/read.ts</summary>

```typescript
import type { Sandbox, Sandboxes } from '@docker/sandboxes';

export function reportedValues(sandbox: Sandbox) {
  return {
    expiresAt: sandbox.effectiveFeatures?.timeouts?.expiresAt,
    platform: sandbox.core.platform,
    cpus: sandbox.core.resources?.cpus ?? undefined,
  };
}

export async function readSandbox(client: Sandboxes, name: string) {
  return reportedValues(await client.get(name));
}
```

</details>

</TabItem>

</Tabs>
