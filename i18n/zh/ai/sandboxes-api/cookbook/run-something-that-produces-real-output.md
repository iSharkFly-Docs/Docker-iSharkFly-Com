---
title: 运行产生实际输出的东西
description: 在返回命令完成时捕获输出的调用和在运行时读取输出的进程之间进行选择。
---

# 运行产生实际输出的东西

选择您的应用程序如何接收命令输出。对于短命令，捕获输出很方便；流式传输让您无需等待完成即可显示进度或处理输出。

从[您的第一个沙箱](/ai/sandboxes-api/cookbook/create-your-first-sandbox)的正在运行的沙箱句柄开始。将命令作为参数数组提供。

## 收集结果 {#1-collect-the-result}

运行进程并等待其结果。检查标准输出、标准错误和退出代码。使用应用程序截止日期，以便命令不能无限期地保持您的请求打开。

此形式为您累积输出。当输出可能很大或您的用户需要进度更新时，首选流式传输。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.processes.run({ args }, { timeoutMs: 300_000 });
```

<details>
<summary>完整 TypeScript 示例：longrun/choose.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function collectOutput(sandbox: Sandbox, args: string[]) {
  return sandbox.processes.run({ args }, { timeoutMs: 300_000 });
}
```

</details>

</TabItem>

</Tabs>

## 在输出到达时流式传输 {#2-stream-output-as-it-arrives}

启动进程，连接到它，并消费输出事件。示例将每个输出块转发到回调并从退出事件返回退出代码。

回调拥有每个块会发生什么：显示它、附加到文件或发送给客户端。不要不加区分地记录敏感输出。

始终关闭连接。在退出事件之前结束的流是不完整的观察，不是成功的证明。保留进程名称以[重新连接](/ai/sandboxes-api/cookbook/find-a-process-you-lost-track-of)而不是立即启动重复命令。

通过 TypeScript 进程句柄打开的连接在您消费输出时会在临时断开后重新连接。它们在最后传递的块之后恢复，如果恢复超过 30 秒则停止，而不重放进程输入。这些连接一旦连接就没有默认的生命周期限制，但您提供的超时仍然限制整个会话。原始流需要显式重新连接。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const process = await sandbox.processes.start(
  { args },
  { idempotencyKey: requestId },
);
const connection = await process.connect();
try {
  for await (const event of connection) {
    if (event.type === 'chunk') write(event.data ?? new Uint8Array());
    if (event.type === 'exited') return event.exitCode ?? 0;
  }
  throw new Error(
    `Output of ${process.name} ended before the command exited`,
  );
} finally {
  await connection.close();
}
```

<details>
<summary>完整 TypeScript 示例：longrun/stream.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function streamOutput(
  sandbox: Sandbox,
  args: string[],
  requestId: string,
  write: (bytes: Uint8Array) => void,
) {
  const process = await sandbox.processes.start(
    { args },
    { idempotencyKey: requestId },
  );
  const connection = await process.connect();
  try {
    for await (const event of connection) {
      if (event.type === 'chunk') write(event.data ?? new Uint8Array());
      if (event.type === 'exited') return event.exitCode ?? 0;
    }
    throw new Error(
      `Output of ${process.name} ended before the command exited`,
    );
  } finally {
    await connection.close();
  }
}
```

</details>

</TabItem>

</Tabs>
