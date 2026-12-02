---
title: 在限制范围内工作
description: 选择支持的计算规格，了解账户配额，并处理拒绝而不进行无限重试。
---

# 在限制范围内工作

限制工作，以便账户限制和临时容量拒绝不会变成无界的重试。

使用[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)。账户限制与 SDK 配置分开；更改客户端不会授予额外容量。

### 选择计算规格

Cloud Sandboxes 使用固定的 CPU 和内存组合作为计费形状：

| 规格 | vCPU | 内存 | SDK 内存值 (MiB) |
| ------ | ----: | -----: | ---------------------: |
| Micro  |     1 |  2 GiB |                   2048 |
| Small  |     2 |  4 GiB |                   4096 |
| Medium |     4 |  8 GiB |                   8192 |
| Large  |     8 | 16 GiB |                  16384 |
| XL     |    16 | 32 GiB |                  32768 |

按名称选择规格，例如 `resources: 'small'`。支持的名称是 `micro`、`small`、`medium`、`large` 和 `xl`。当您省略资源时，Kit 启动默认为 Small。显式设置优先。

您仍然可以直接提供 CPU 和内存。使用支持的组合；1 个 CPU 配 1024 MiB 在 Cloud Sandboxes 中不受支持。保存的镜像提供自己的资源，因此从该镜像创建时不要覆盖它们。您的账户和可用容量决定请求是否可以被接受。有关价格，请检查您的 Docker 计费条款。

### 了解账户配额

默认限制是 10 个并发沙箱、50 个存储的沙箱、100 个卷、100 个密钥和 3 个同时准备的镜像。这些是账户范围的默认值，不是每个用户的单独配额。您的账户可能有不同的限制；在为大型工作负载确定规格之前，请与 Docker 确认。

停止普通沙箱释放其并发槽位但将其保留在存储使用中。启动或恢复它需要再次获得槽位。配置为在超时时自动重启的始终在线沙箱即使在停止时也保留其并发预留。删除不再需要的沙箱以释放存储使用。

## 计算现有沙箱 {#1-count-existing-sandboxes}

遍历所有沙箱页面并计算您可见的资源。这为您的应用程序提供使用情况观察，不是预留或权威配额余额。其他用户可以在同一账户中持有您的列表不显示的资源。

另一个调用者可以在之后立即创建沙箱。将创建响应视为最终决定，即使您的计数看起来低于计划的限制。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
let count = 0;
for await (const sandbox of client.all({ pageSize })) {
  if (sandbox.name) count++;
}
return count;
```

<details>
<summary>完整 TypeScript 示例：limits/budget.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function countSandboxes(client: Sandboxes, pageSize: number) {
  let count = 0;
  for await (const sandbox of client.all({ pageSize })) {
    if (sandbox.name) count++;
  }
  return count;
}
```

</details>

</TabItem>

</Tabs>

## 在拒绝后退避 {#2-back-off-after-a-refusal}

在提供时使用服务器的重试延迟，并为相同的创建请求保持相同的幂等性密钥。限制尝试次数并为整体操作设置截止日期。

示例拥有重试循环，禁用自动 SDK 重试，并设置整体超时。不要在不考虑它们组合的尝试次数和截止日期的情况下分层两个重试策略。

配额拒绝可能需要清理或账户更改而不是另一个立即请求。在界限后停止，报告失败，并保持任何已接受的沙箱身份可供检查。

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
      error.raw.code !== 'resourceExhausted' ||
      attempt + 1 === attempts
    )
      throw error;
    await pause(retryAfter(error, fallbackMs), undefined, { signal });
  }
}
throw new Error('attempt count was validated');
```

<details>
<summary>完整 TypeScript 示例：limits/backoff.ts</summary>

```typescript
import { setTimeout as pause } from 'node:timers/promises';
import {
  RequestError,
  type Sandbox,
  type Sandboxes,
} from '@docker/sandboxes';

export async function createWithBackoff(
  client: Sandboxes,
  displayName: string,
  attempts: number,
  fallbackMs: number,
  requestId: string,
): Promise<Sandbox> {
  if (!Number.isInteger(attempts) || attempts < 1)
    throw new Error(`attempts must be at least 1, got ${attempts}`);
  const signal = AbortSignal.timeout(300000);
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
        error.raw.code !== 'resourceExhausted' ||
        attempt + 1 === attempts
      )
        throw error;
      await pause(retryAfter(error, fallbackMs), undefined, { signal });
    }
  }
  throw new Error('attempt count was validated');
}

export function retryAfter(
  error: RequestError,
  fallbackMs: number,
): number {
  const header = error.retryAfter?.trim();
  if (header) {
    const delay = /^\d+(?:\.\d+)?$/.test(header)
      ? Number(header) * 1000
      : /^(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*,?\s/.test(header)
        ? Math.max(0, Date.parse(header) - Date.now())
        : NaN;
    if (Number.isFinite(delay) && delay >= 0) return delay;
  }
  return error.decoded.retryDelayMs ?? fallbackMs;
}
```

</details>

</TabItem>

</Tabs>
