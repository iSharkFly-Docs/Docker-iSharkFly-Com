---
title: 快照和分叉沙箱
description: 将正在运行的沙箱的状态捕获为快照，然后从该快照启动新沙箱。
---

# 快照和分叉沙箱

保存沙箱的状态，以便您可以稍后从同一点启动另一个沙箱。快照与其源沙箱分开；恢复它会创建一个具有自己身份的新沙箱。

使用[经过身份验证的客户端](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)和正在运行的沙箱的资源名称。

## 捕获快照 {#1-capture-a-snapshot}

选择显示名称、捕获模式和幂等性密钥。当您需要文件系统时使用仅磁盘捕获。仅当您的环境支持并且您需要运行状态时才请求内存。

示例等待捕获完成并返回快照句柄。保留返回的名称以供恢复。

失败的捕获携带失败详细信息；超时的等待不能证明捕获被取消。

快照可能包含凭据和私有项目数据。限制对它们的访问，特别是在捕获内存时。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const snapshot = await sandbox.snapshot(
  {
    displayName: snapshotName,
    captureMode: withMemory ? 'all' : 'disk',
  },
  { idempotencyKey: requestId },
);
return snapshot.waitUntilReady();
```

<details>
<summary>完整 TypeScript 示例：snapshots/create.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function createSnapshot(
  client: Sandboxes,
  sandboxName: string,
  snapshotName: string,
  withMemory: boolean,
  requestId: string,
) {
  const sandbox = await client.get(sandboxName);
  const snapshot = await sandbox.snapshot(
    {
      displayName: snapshotName,
      captureMode: withMemory ? 'all' : 'disk',
    },
    { idempotencyKey: requestId },
  );
  return snapshot.waitUntilReady();
}
```

</details>

</TabItem>

</Tabs>

## 恢复到另一个沙箱 {#2-restore-into-another-sandbox}

使用就绪快照的名称和新沙箱的显示名称。示例等待恢复的沙箱运行。

调用返回沙箱句柄，准备好运行命令或传输文件。

源沙箱不需要保持运行。恢复不会替换它。保存新沙箱的名称并在完成后单独删除它。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const sandbox = await snapshot.restore(
  { displayName: newSandboxName },
  { timeoutMs: 300_000, idempotencyKey: requestId },
);
return sandbox.waitUntilRunning();
```

<details>
<summary>完整 TypeScript 示例：snapshots/restore.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function restoreSnapshot(
  client: Sandboxes,
  snapshotName: string,
  newSandboxName: string,
  requestId: string,
) {
  const snapshot = await client.snapshots.get(snapshotName);
  const sandbox = await snapshot.restore(
    { displayName: newSandboxName },
    { timeoutMs: 300_000, idempotencyKey: requestId },
  );
  return sandbox.waitUntilRunning();
}
```

</details>

</TabItem>

</Tabs>

## 查找保存的快照 {#3-find-saved-snapshots}

列出源沙箱的快照。示例跟随所有页面并返回摘要。如果您需要其当前状态或完整元数据，请在恢复之前读取选定的快照。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return client.snapshots.all({ sandbox: sandboxName }).collect();
```

<details>
<summary>完整 TypeScript 示例：snapshots/list.ts</summary>

```typescript
import type { Sandboxes } from '@docker/sandboxes';

export async function listSnapshots(
  client: Sandboxes,
  sandboxName: string,
) {
  return client.snapshots.all({ sandbox: sandboxName }).collect();
}
```

</details>

</TabItem>

</Tabs>

## 删除快照 {#4-delete-a-snapshot}

当您不再需要该恢复点时通过句柄删除。删除移除快照，而不是已经从它恢复的沙箱。当从它恢复的沙箱仍在运行时，快照删除会被拒绝。

删除源沙箱和删除其快照是单独的清理步骤。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
await snapshot.delete();
```

<details>
<summary>完整 TypeScript 示例：snapshots/delete.ts</summary>

```typescript
import type { Snapshot } from '@docker/sandboxes';

export async function deleteSnapshot(snapshot: Snapshot) {
  await snapshot.delete();
}
```

</details>

</TabItem>

</Tabs>
