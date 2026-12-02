---
title: 在云沙箱中运行交互式 shell
description: 在伪终端上启动 shell，通过一个连接发送输入并读取其输出，再次连接并获取服务保留的输出，然后停止它。
---

# 在云沙箱中运行交互式 shell

当进程期望交互式输入时，使用终端运行它。终端会话与捕获的命令不同：您管理输入、输出和连接生命周期。

使用来自[您的第一个沙箱](/ai/sandboxes-api/cookbook/create-your-first-sandbox)的正在运行的沙箱句柄。将命令作为参数数组传递，例如 `['sh']`。

## 启动终端进程 {#1-start-a-terminal-process}

使用伪终端和初始终端大小启动进程。返回的进程句柄标识此会话。如果您想稍后重新连接，请保存其资源名称。

对此启动请求使用一个幂等性密钥。重新连接不需要启动另一个进程。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.processes.start(
  { args, pty: { initialSize: { rows: 40, cols: 120 } } },
  { idempotencyKey: requestId },
);
```

<details>
<summary>完整 TypeScript 示例：shell/create.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function createProcess(
  sandbox: Sandbox,
  args: string[],
  requestId: string,
) {
  return sandbox.processes.start(
    { args, pty: { initialSize: { rows: 40, cols: 120 } } },
    { idempotencyKey: requestId },
  );
}
```

</details>

</TabItem>

</Tabs>

## 发送输入并读取输出 {#2-send-input-and-read-output}

连接到进程，写入输入，并消费输出事件。此示例发送有限的输入缓冲区并关闭标准输入；终端应用程序应保持输入打开直到用户完成。

将输出块转发到您的终端或回调。退出事件报告进程退出代码。没有该事件的连接结束不能确定命令已完成。

当您停止消费时关闭连接。关闭连接和终止进程是单独的操作。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const connection = await process.connect();
try {
  await connection.write(stdin);
  await connection.closeStdin();
  for await (const event of connection) {
    if (event.type === 'chunk')
      write(
        event.data ?? new Uint8Array(),
        BigInt(event.streamSequence ?? '0'),
      );
    if (event.type === 'exited') return event.exitCode ?? 0;
  }
  throw new Error(
    `Stream for ${process.name} ended before the process exited`,
  );
} finally {
  await connection.close();
}
```

<details>
<summary>完整 TypeScript 示例：shell/attach.ts</summary>

```typescript
import type { Process } from '@docker/sandboxes';

export async function attachToProcess(
  process: Process,
  stdin: Uint8Array,
  write: (bytes: Uint8Array, sequence: bigint) => void,
) {
  const connection = await process.connect();
  try {
    await connection.write(stdin);
    await connection.closeStdin();
    for await (const event of connection) {
      if (event.type === 'chunk')
        write(
          event.data ?? new Uint8Array(),
          BigInt(event.streamSequence ?? '0'),
        );
      if (event.type === 'exited') return event.exitCode ?? 0;
    }
    throw new Error(
      `Stream for ${process.name} ended before the process exited`,
    );
  } finally {
    await connection.close();
  }
}
```

</details>

</TabItem>

</Tabs>

## 断开连接后恢复输出 {#3-resume-output-after-a-disconnect}

在处理每个输出块后记录序列号。重新连接时，传递最后处理的序列号以从该点之后恢复。

通过 TypeScript 进程句柄打开的连接在您消费输出时会在临时断开后自动恢复。它们使用传递到您应用程序的最后一个块，而不是您应用程序保存在其他地方的最后一个块。原始流需要显式重新连接。如果您需要在应用程序重新启动后恢复，请保留您自己的游标。输入永远不会重放；如果写入失败，请在再次发送该输入之前检查进程。

保留进程名称与游标一起。来自一个进程的游标无法识别来自另一个进程的输出。仅在您的应用程序处理了相应的输出后才持久化游标。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const connection = await process.connect({ resumeFrom });
let lastSequence = BigInt(resumeFrom);
try {
  for await (const event of connection) {
    if (event.type === 'chunk') {
      write(
        event.data ?? new Uint8Array(),
        (lastSequence = BigInt(event.streamSequence ?? '0')),
      );
    }
  }
  return lastSequence;
} finally {
  await connection.close();
}
```

<details>
<summary>完整 TypeScript 示例：shell/resume.ts</summary>

```typescript
import type { Process } from '@docker/sandboxes';

export async function resumeProcessOutput(
  process: Process,
  resumeFrom: bigint,
  write: (bytes: Uint8Array, sequence: bigint) => void,
) {
  const connection = await process.connect({ resumeFrom });
  let lastSequence = BigInt(resumeFrom);
  try {
    for await (const event of connection) {
      if (event.type === 'chunk') {
        write(
          event.data ?? new Uint8Array(),
          (lastSequence = BigInt(event.streamSequence ?? '0')),
        );
      }
    }
    return lastSequence;
  } finally {
    await connection.close();
  }
}
```

</details>

</TabItem>

</Tabs>

## 发送信号 {#4-send-a-signal}

通过名称获取进程并发送您的应用程序打算的信号。当进程应该清理其自己的文件时，使用优雅终止信号。

信号对进程操作；它们不删除沙箱。工作完成后单独[删除沙箱](/ai/sandboxes-api/cookbook/delete-a-cloud-sandbox)。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const process = await sandbox.processes.get(name);
await process.signal(signal);
```

<details>
<summary>完整 TypeScript 示例：shell/signal.ts</summary>

```typescript
import type { Sandbox, Process } from '@docker/sandboxes';

export async function signalProcess(
  sandbox: Sandbox,
  name: string,
  signal: Parameters<Process['signal']>[0],
) {
  const process = await sandbox.processes.get(name);
  await process.signal(signal);
}
```

</details>

</TabItem>

</Tabs>
