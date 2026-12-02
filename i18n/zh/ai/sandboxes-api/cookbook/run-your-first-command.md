---
title: 运行您的第一个命令
description: 连接到正在运行的沙箱，在其中运行命令，并区分命令失败退出和调用失败。
---

# 运行您的第一个命令

在现有沙箱中运行命令并收集其输出。从[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)和[您第一次启动](/ai/sandboxes-api/cookbook/create-your-first-sandbox)返回的沙箱名称开始。

对于大多数命令，使用进程集合的 run 助手。它启动进程并等待其结果。

## 打开沙箱 {#1-open-the-sandbox}

通过其资源名称获取沙箱。返回的句柄公开进程和文件，并管理其经过身份验证的连接。您不需要将沙箱地址或 Docker 令牌复制到第二个客户端。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.get(name);
```

<details>
<summary>完整 TypeScript 示例：exec/endpoint.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function processesAt(client: Sandboxes, name: string) {
  return client.get(name);
}
```

</details>

</TabItem>

</Tabs>

## 使用进程 run 助手 {#2-use-the-process-run-helper}

传递一个参数数组：程序后跟其参数，例如 `['echo', 'Hello from Docker Sandboxes']`。参数不是 shell 语法。对于管道、重定向或变量展开，请使用 `sh -c` 并将您的脚本作为下一个参数运行。

run 助手在收集输出后返回进程结果。成功的 SDK 调用并不意味着命令成功：检查其退出代码。标准错误是诊断输出，即使退出代码为零也可能非空。

SDK 错误意味着请求、等待或连接失败。保留错误携带的进程句柄（如果可用），以便您可以检查它而不是开始重复工作。[错误处理](/ai/sandboxes-api/cookbook/handle-errors-and-degradation)解释了这种区别。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.processes.run({ args }, { timeoutMs: 300_000 });
```

<details>
<summary>完整 TypeScript 示例：exec/outcome.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function classifyOutcome(sandbox: Sandbox, args: string[]) {
  return sandbox.processes.run({ args }, { timeoutMs: 300_000 });
}
```

</details>

</TabItem>

</Tabs>

## 可选：直接执行命令 {#3-optional-execute-a-command-directly}

对于只需要在退出后获取输出的短命令，直接执行更简单：一个请求等待命令并返回其捕获的输出和退出代码，无需单独的进程创建和输出读取序列。

在将捕获的输出视为完整之前检查 incomplete 标志。当您需要在命令运行时获取输出时，选择[流式输出](/ai/sandboxes-api/cookbook/run-something-that-produces-real-output)。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const result = await endpoint.api.exec({ body: { cmd: args } });
```

<details>
<summary>完整 TypeScript 示例：exec/exec.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function runCommand(sandbox: Sandbox, args: string[]) {
  const endpoint = await sandbox.endpointClient(['sandboxesExec'], 'exec');
  try {
    const result = await endpoint.api.exec({ body: { cmd: args } });
    return {
      exitCode: result.exitCode ?? 0,
      stdout: new TextDecoder().decode(result.stdout),
      stderr: new TextDecoder().decode(result.stderr),
      incomplete: result.incomplete ?? false,
    };
  } finally {
    await endpoint.close();
  }
}
```

</details>

</TabItem>

</Tabs>
