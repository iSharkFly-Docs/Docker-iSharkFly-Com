---
title: 创建您的第一个沙箱
description: 启动一个 kit，在其沙箱中运行命令，并检查结果。
---

# 创建您的第一个沙箱

从 kit 创建沙箱并在其中运行命令。Kit 为工具或代理捆绑了镜像和配置。`shell` kit 是一个有用的首选，因为问候命令不需要模型提供商凭据。

首先[安装 SDK](/ai/sandboxes-api/install) 并[向 Docker 进行身份验证](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)。将经过身份验证的客户端与 kit 名称和命令一起传递给此示例。

## 启动 kit 并运行命令 {#1-launch-a-kit-and-run-a-command}

选择 `shell` 作为 kit 名称，并传递 `['echo', 'Hello from Docker Sandboxes']` 作为命令。示例请求 2 个 CPU 和 4096 MiB 内存。为其他工作负载选择规格时，请参阅[计算规格和账户限制](/ai/sandboxes-api/cookbook/work-within-the-limits)。

示例启动 kit，等待沙箱运行，并通过沙箱的进程集合运行命令。SDK 处理连接及其沙箱范围的凭据。

成功的问候在 `stdout` 中返回 `Hello from Docker Sandboxes` 和退出代码零。有关参数数组、shell 语法和解释命令结果，请参阅[运行您的第一个命令](/ai/sandboxes-api/cookbook/run-your-first-command)。

保留返回的沙箱名称。此示例使沙箱可用于下一个指南。完成后[删除它](/ai/sandboxes-api/cookbook/delete-a-cloud-sandbox)；关闭 SDK 客户端不会删除它。如果等待在创建被接受后超时，沙箱仍可能存在。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const created = await client.kits.launch(
  kitName,
  { resources: { cpus: 2, memoryMib: 4096 } },
  { timeoutMs, signal },
);
const sandbox = await created.waitUntilRunning({ timeoutMs, signal });
const result = await sandbox.processes.run(
  { args },
  { timeoutMs, signal },
);
return { sandbox, result };
```

<details>
<summary>完整 TypeScript 示例：quickstart/run.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function createAndRun(
  client: Sandboxes,
  kitName: string,
  args: string[],
  timeoutMs = 300_000,
) {
  const signal = AbortSignal.timeout(timeoutMs);
  const created = await client.kits.launch(
    kitName,
    { resources: { cpus: 2, memoryMib: 4096 } },
    { timeoutMs, signal },
  );
  const sandbox = await created.waitUntilRunning({ timeoutMs, signal });
  const result = await sandbox.processes.run(
    { args },
    { timeoutMs, signal },
  );
  return { sandbox, result };
}
```

</details>

</TabItem>

</Tabs>

## 自动清理临时沙箱 {#2-clean-up-a-temporary-sandbox-automatically}

对于单个任务，作用域沙箱助手创建沙箱，运行您的回调，并在之后尝试删除，包括回调失败时。此示例显式停止沙箱并在助手尝试删除之前等待该转换。为任务提供适当的命令参数和创建选项；对于已发布的镜像，设置其引用和资源。

清理有自己的截止日期。如果失败，请检查工作流错误和保留的沙箱标识，以便您可以完成清理。不要将客户端超时视为沙箱已删除的确认。

接下来，[选择一个代理 kit](/ai/sandboxes-api/cookbook/add-tools-with-kits) 或[使用进程](/ai/sandboxes-api/cookbook/run-your-first-command)。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.withSandbox(options, async (sandbox) => {
  const outcome = await sandbox.processes
    .run({ args }, { timeoutMs: 300_000 })
    .then(
      (value) => ({ value }),
      (error: unknown) => ({ error }),
    );
  try {
    const cleanup = { signal: AbortSignal.timeout(30_000) };
    const current = await client.get(sandbox.name, cleanup);
    if (current.uid !== sandbox.uid)
      throw new Error(
        'Sandbox identity changed; refusing to stop a replacement',
      );
    const stopped = await current.stop(cleanup);
    await stopped.waitUntilStopped(cleanup);
  } catch (error) {
    if ('error' in outcome)
      throw new AggregateError(
        [outcome.error, error],
        'Command and stop both failed',
      );
    throw error;
  }
  if ('error' in outcome) throw outcome.error;
  return outcome.value;
});
```

<details>
<summary>完整 TypeScript 示例：quickstart/scoped.ts</summary>

```typescript
import type { ClientCreateOptions, Sandboxes } from '@docker/sandboxes';

export async function runTemporary(
  client: Sandboxes,
  options: ClientCreateOptions,
  args: string[],
) {
  return client.withSandbox(options, async (sandbox) => {
    const outcome = await sandbox.processes
      .run({ args }, { timeoutMs: 300_000 })
      .then(
        (value) => ({ value }),
        (error: unknown) => ({ error }),
      );
    try {
      const cleanup = { signal: AbortSignal.timeout(30_000) };
      const current = await client.get(sandbox.name, cleanup);
      if (current.uid !== sandbox.uid)
        throw new Error(
          'Sandbox identity changed; refusing to stop a replacement',
        );
      const stopped = await current.stop(cleanup);
      await stopped.waitUntilStopped(cleanup);
    } catch (error) {
      if ('error' in outcome)
        throw new AggregateError(
          [outcome.error, error],
          'Command and stop both failed',
        );
      throw error;
    }
    if ('error' in outcome) throw outcome.error;
    return outcome.value;
  });
}
```

</details>

</TabItem>

</Tabs>
