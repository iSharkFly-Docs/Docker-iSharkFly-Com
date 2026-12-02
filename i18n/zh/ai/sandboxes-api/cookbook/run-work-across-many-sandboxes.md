---
title: 跨多个沙箱运行工作
description: 在您持有的每个正在运行的沙箱上运行一个命令，一次运行有限数量，并在某些失败时读取每个沙箱的一个答案。
---

# 跨多个沙箱运行工作

在保持并发有界的同时跨多个现有沙箱运行命令。这可以收集诊断信息或将相同的任务应用于一组独立的工作区。

使用[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)和参数数组。仅在您的应用程序为此任务拥有的沙箱中运行命令。

## 选择正在运行的沙箱 {#1-select-running-sandboxes}

遍历沙箱集合并保留正在运行的句柄。示例选择客户端可见的所有正在运行的沙箱；在执行具有副作用的命令之前，将该选择缩小到您的应用程序的作业。

列出和执行是单独的请求。沙箱可以在它们之间更改状态，因此执行步骤仍然需要处理失败。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const running: Sandbox[] = [];
for await (const sandbox of client.all()) {
  if (sandbox.status === 'running') running.push(sandbox);
}
return running;
```

<details>
<summary>完整 TypeScript 示例：fanout/spread.ts</summary>

```typescript
import type { Sandbox, Sandboxes } from '@docker/sandboxes';

export async function runningSandboxes(client: Sandboxes) {
  const running: Sandbox[] = [];
  for await (const sandbox of client.all()) {
    if (sandbox.status === 'running') running.push(sandbox);
  }
  return running;
}
```

</details>

</TabItem>

</Tabs>

## 收集单个结果 {#2-collect-individual-results}

选择并发界限并在每个选定的沙箱上运行命令。示例将每个结果或失败与沙箱名称一起保留，这样一个失败的请求不会丢弃所有其他结果。

检查请求失败和进程退出代码。返回的进程结果可能包含非零退出代码。

将并发保持在您账户的限制和应用程序的内存预算以下。对于大输出，流式传输结果而不是全部收集。示例不删除现有沙箱。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const outcomes: Outcome[] = [];
const size = Number.isFinite(bound) ? Math.max(1, Math.trunc(bound)) : 1;
for (let start = 0; start < sandboxes.length; start += size) {
  const group = sandboxes.slice(start, start + size);
  const settled = await Promise.allSettled(
    group.map((sandbox) =>
      sandbox.processes.run({ args }, { timeoutMs: 300_000 }),
    ),
  );
  settled.forEach((result, index) => {
    outcomes.push(
      result.status === 'fulfilled'
        ? { sandboxName: group[index].name, response: result.value }
        : { sandboxName: group[index].name, failure: result.reason },
    );
  });
}
return outcomes;
```

<details>
<summary>完整 TypeScript 示例：fanout/gather.ts</summary>

```typescript
import type { RunResult, Sandbox } from '@docker/sandboxes';

export type Outcome = {
  sandboxName: string;
  response?: RunResult;
  failure?: unknown;
};

export async function runOnEach(
  sandboxes: Sandbox[],
  args: string[],
  bound: number,
) {
  const outcomes: Outcome[] = [];
  const size = Number.isFinite(bound) ? Math.max(1, Math.trunc(bound)) : 1;
  for (let start = 0; start < sandboxes.length; start += size) {
    const group = sandboxes.slice(start, start + size);
    const settled = await Promise.allSettled(
      group.map((sandbox) =>
        sandbox.processes.run({ args }, { timeoutMs: 300_000 }),
      ),
    );
    settled.forEach((result, index) => {
      outcomes.push(
        result.status === 'fulfilled'
          ? { sandboxName: group[index].name, response: result.value }
          : { sandboxName: group[index].name, failure: result.reason },
      );
    });
  }
  return outcomes;
}
```

</details>

</TabItem>

</Tabs>
