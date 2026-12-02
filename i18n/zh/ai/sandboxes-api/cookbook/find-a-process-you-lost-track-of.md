---
title: 找到您跟丢的进程
description: 通过创建时给它的会话标签查找正在运行的进程，然后从其自己报告发布的恢复点获取其输出。
---

# 找到您跟丢的进程

在丢失进程连接后重新连接到工作。启动新命令可能会重复效果，因此首先查找您已经启动的进程。

通过 TypeScript 进程句柄打开的连接在您消费输出时会从临时断开中恢复。它们重新连接到同一个进程并在最后传递的块之后恢复，每个恢复周期有 30 秒的预算。它们永远不会重新启动命令或重放终端输入。原始流需要显式重新连接。当自动恢复停止、您关闭连接或您的应用程序重新启动时，请使用本指南。

您需要一个当前的沙箱句柄和您的应用程序在启动进程时分配的会话标签。会话标签是可搜索的元数据，不是进程的资源名称。

## 查找正在运行的会话 {#1-find-the-running-session}

列出按会话和运行状态过滤的进程。示例跟随分页。如果多个进程匹配，请通过其保存的名称或元数据选择预期的资源，而不是附加到任意结果。

空列表意味着没有正在运行的进程匹配。它不能证明原始命令从未启动：它可能已经退出。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.processes
  .all({ filter: `session=${session},state=running` })
  .collect();
```

<details>
<summary>完整 TypeScript 示例：reconnect/list.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function findSession(sandbox: Sandbox, session: string) {
  return sandbox.processes
    .all({ filter: `session=${session},state=running` })
    .collect();
}
```

</details>

</TabItem>

</Tabs>

## 重新连接到其输出 {#2-reconnect-to-its-output}

连接到选定的进程句柄并消费输出事件。示例从该句柄报告的最后序列恢复。

对于传递到另一个系统，保留您自己的游标，记录该系统实际处理的最后一个块。进程报告的最新序列可能在该游标之前。当您需要从保存的位置重放时，使用[显式输出恢复](/ai/sandboxes-api/cookbook/run-an-interactive-shell-in-a-cloud-sandbox)。

完成后关闭连接。如果连接再次断开，保留进程名称；不要用第二次进程启动来替代重新连接。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const connection = await process.connect({
  resumeFrom: process.lastStreamSequence,
});
let lastSequence = BigInt(process.lastStreamSequence ?? '0');
try {
  for await (const event of connection) {
    if (event.type === 'chunk')
      write(
        event.data ?? new Uint8Array(),
        (lastSequence = BigInt(event.streamSequence ?? '0')),
      );
  }
  return lastSequence;
} finally {
  await connection.close();
}
```

<details>
<summary>完整 TypeScript 示例：reconnect/attach.ts</summary>

```typescript
import type { Process } from '@docker/sandboxes';

export async function rejoinProcess(
  process: Process,
  write: (bytes: Uint8Array, sequence: bigint) => void,
) {
  const connection = await process.connect({
    resumeFrom: process.lastStreamSequence,
  });
  let lastSequence = BigInt(process.lastStreamSequence ?? '0');
  try {
    for await (const event of connection) {
      if (event.type === 'chunk')
        write(
          event.data ?? new Uint8Array(),
          (lastSequence = BigInt(event.streamSequence ?? '0')),
        );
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
