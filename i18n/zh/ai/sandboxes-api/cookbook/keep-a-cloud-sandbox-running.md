---
title: 保持云沙箱运行
description: 选择沙箱的生命周期以及结束时会发生什么，然后在截止日期之前续期生命周期。
---

# 保持云沙箱运行

设置沙箱生命周期以防止废弃的工作无限期运行，并选择过期时会发生什么。

您需要一个[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)和托管镜像。启动 kit 时可以提供相同的生命周期选项。

## 在创建时设置生命周期 {#1-set-the-lifetime-at-creation}

以 SDK 显示的单位传递生命周期并选择过期操作。示例接受秒并转换为 SDK 的持续时间表示。

停止保留沙箱供以后使用；删除移除它。检查您的选择是否与应用程序在过期后是否需要沙箱的文件相匹配。账户限制可能会限制允许的持续时间和操作。

具有始终在线访问权限的账户可以选择重启操作。这通过自动停止和恢复周期保留内存。它在停止时保留并发预留，与响应传入请求重新启动不同。

示例等待启动。其等待截止日期与沙箱生命周期分开：结束客户端等待不会删除沙箱。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const sandbox = await client.create(
  {
    displayName: name,
    image,
    lifecycle: {
      timeoutMs: lifeSeconds * 1_000,
      onTimeout: stopOnTimeout ? 'stop' : 'delete',
    },
  },
  { timeoutMs: 300_000, idempotencyKey: requestId },
);
return sandbox.waitUntilRunning();
```

<details>
<summary>完整 TypeScript 示例：timeout/deadline.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function createWithDeadline(
  client: Sandboxes,
  name: string,
  image: string,
  lifeSeconds: number,
  stopOnTimeout: boolean,
  requestId: string,
) {
  const sandbox = await client.create(
    {
      displayName: name,
      image,
      lifecycle: {
        timeoutMs: lifeSeconds * 1_000,
        onTimeout: stopOnTimeout ? 'stop' : 'delete',
      },
    },
    { timeoutMs: 300_000, idempotencyKey: requestId },
  );
  return sandbox.waitUntilRunning();
}
```

</details>

</TabItem>

</Tabs>

## 延长剩余生命周期 {#2-extend-the-remaining-lifetime}

使用 `renewTimeout()` 延长沙箱的剩余生命周期。传递从服务接受续期时起的所需持续时间，而不是添加到现有截止日期的增量。续期只能延长生命周期；不能缩短它。

在过期之前续期配置的超时。如果调用失败，检查沙箱的当前状态而不是假设续期已生效。

服务管理自动重启沙箱的超时；不要自己续期它们。

对于停止后请求触发的重启，请参阅[按需恢复](/ai/sandboxes-api/cookbook/let-a-stopped-sandbox-resume-on-demand)。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.renewTimeout({ timeoutMs: remainingSeconds * 1_000 });
```

<details>
<summary>完整 TypeScript 示例：timeout/renew.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function renewSandboxTimeout(
  client: Sandboxes,
  name: string,
  remainingSeconds: number,
) {
  const sandbox = await client.get(name);
  return sandbox.renewTimeout({ timeoutMs: remainingSeconds * 1_000 });
}
```

</details>

</TabItem>

</Tabs>
