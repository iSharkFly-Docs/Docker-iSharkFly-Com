---
title: 重试而不创建重复
description: 在一个请求 ID 下重试沙箱或进程创建，这样无法解释的失败永远不会留下两个副本。
---

# 重试而不创建重复

重试请求而不创建重复工作。幂等性密钥标识一个逻辑操作，例如为特定作业创建沙箱。

使用[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)。生成一次密钥，然后如果重试可能发生在另一个程序运行中，将其与作业一起持久化。

## 重试相同的创建请求 {#1-retry-the-same-create-request}

在每次尝试中重用相同的密钥和有效负载。示例重试临时可用性拒绝并禁用自动 SDK 重试。不要在不考虑它们总尝试次数的情况下同时运行您自己的重试循环和 SDK 的。

使用截止日期和有界的尝试次数。对于生产重试调度，添加延迟和抖动或使用 SDK 配置的重试行为。在保持密钥的同时更改有效负载不是更新；它与原始请求冲突。

已接受的创建返回沙箱的资源数据。保存其名称并使用客户端的 get 方法获取句柄。读取或等待该资源以跟踪进度，而不是重复创建使其前进。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
for (let attempt = 0; attempt < attempts; attempt++) {
  try {
    return await client.kits.launch(
      'shell',
      { displayName, resources: { cpus: 2, memoryMib: 4096 } },
      {
        idempotencyKey: requestId,
        timeoutMs: 300_000,
        signal,
        maxRetries: 0,
      },
    );
  } catch (error) {
    if (
      !(error instanceof RequestError) ||
      error.raw.code !== 'unavailable' ||
      attempt + 1 === attempts
    )
      throw error;
  }
}
```

<details>
<summary>完整 TypeScript 示例：idempotency/retry.ts</summary>

```typescript
import { RequestError, type Sandboxes } from '@docker/sandboxes';

export async function createWithRetry(
  client: Sandboxes,
  displayName: string,
  requestId: string,
  attempts: number,
) {
  if (!Number.isInteger(attempts) || attempts < 1)
    throw new RangeError('attempts must be at least 1');
  const signal = AbortSignal.timeout(300_000);
  for (let attempt = 0; attempt < attempts; attempt++) {
    try {
      return await client.kits.launch(
        'shell',
        { displayName, resources: { cpus: 2, memoryMib: 4096 } },
        {
          idempotencyKey: requestId,
          timeoutMs: 300_000,
          signal,
          maxRetries: 0,
        },
      );
    } catch (error) {
      if (
        !(error instanceof RequestError) ||
        error.raw.code !== 'unavailable' ||
        attempt + 1 === attempts
      )
        throw error;
    }
  }
  throw new Error('attempt count was validated');
}
```

</details>

</TabItem>

</Tabs>

## 只启动一次进程 {#2-start-a-process-once}

使用自己的幂等性密钥启动进程并保留返回的进程名称。在丢失响应或连接后，在启动另一个进程之前找到该进程。

密钥不会使每个操作都可以安全重放。重复进程输入、信号或文件写入可能会产生第二次效果。对于丢失的流使用[进程重新连接](/ai/sandboxes-api/cookbook/find-a-process-you-lost-track-of)，并在重复不确定的写入之前检查文件。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.processes.start({ args }, { idempotencyKey: requestId });
```

<details>
<summary>完整 TypeScript 示例：idempotency/unsafe.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function createProcessOnce(
  sandbox: Sandbox,
  args: string[],
  requestId: string,
) {
  return sandbox.processes.start({ args }, { idempotencyKey: requestId });
}
```

</details>

</TabItem>

</Tabs>
