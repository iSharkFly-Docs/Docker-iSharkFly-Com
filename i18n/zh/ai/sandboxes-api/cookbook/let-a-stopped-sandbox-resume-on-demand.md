---
title: 让停止的沙箱按需恢复
description: 在创建时选择停止的云沙箱是否在请求到达其发布端口之一时自行启动，然后读取生效的设置。
---

# 让停止的沙箱按需恢复

让对已发布应用程序的请求启动已停止的沙箱。这适合应该按需可用而无需在使用之间保持活动的应用程序。

使用[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)和启动应用程序的托管镜像。在依赖请求到达之前[发布其端口](/ai/sandboxes-api/cookbook/expose-a-port-from-a-cloud-sandbox)。

## 在创建时配置恢复 {#1-configure-resume-on-creation}

在沙箱的生命周期选项中设置自动恢复。当您想要服务默认值时省略该值；显式设置 false 以禁用它。

示例等待初始启动。自动恢复不会恢复已删除的沙箱，也不会替换应用程序启动配置。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const sandbox = await client.create(
  { displayName: name, image, lifecycle: { autoResume } },
  { timeoutMs: 300_000, idempotencyKey: requestId },
);
return sandbox.waitUntilRunning();
```

<details>
<summary>完整 TypeScript 示例：wake/configure.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function createWithAutoResume(
  client: Sandboxes,
  name: string,
  image: string,
  autoResume: boolean | undefined,
  requestId: string,
) {
  const sandbox = await client.create(
    { displayName: name, image, lifecycle: { autoResume } },
    { timeoutMs: 300_000, idempotencyKey: requestId },
  );
  return sandbox.waitUntilRunning();
}
```

</details>

</TabItem>

</Tabs>

## 读取有效设置 {#2-read-the-effective-setting}

获取沙箱并检查有效的生命周期自动恢复值及其状态。示例回退到旧响应的超时值，如果两个值都不存在则报告错误。缺失的值是未知，不是禁用。

这检查服务记录的内容；它不向应用程序发送请求或证明应用程序可以启动。仍然需要身份验证。

要验证整个流程，停止沙箱，请求其已发布的应用程序 URL，并确认应用程序变为就绪。考虑启动时间并保持应用程序自己的身份验证启用。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const sandbox = await client.get(name);
const active =
  sandbox.effectiveFeatures?.lifecycle?.autoResume ??
  sandbox.effectiveFeatures?.timeouts?.autoResume;
if (active == null) {
  throw new Error(`sandbox ${name}: auto-resume setting is unknown`);
}
return {
  autoResume: active,
  status: sandbox.status,
};
```

<details>
<summary>完整 TypeScript 示例：wake/verify.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function autoResumeInForce(client: Sandboxes, name: string) {
  const sandbox = await client.get(name);
  const active =
    sandbox.effectiveFeatures?.lifecycle?.autoResume ??
    sandbox.effectiveFeatures?.timeouts?.autoResume;
  if (active == null) {
    throw new Error(`sandbox ${name}: auto-resume setting is unknown`);
  }
  return {
    autoResume: active,
    status: sandbox.status,
  };
}
```

</details>

</TabItem>

</Tabs>
