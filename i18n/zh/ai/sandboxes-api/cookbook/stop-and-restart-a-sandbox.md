---
title: 停止和重启沙箱
description: 停止正在运行的沙箱而不删除它，等待停止完成，并在需要时再次启动同一个沙箱。
---

# 停止和重启沙箱

当您想保留沙箱的磁盘但暂停其执行时，停止它。稍后启动同一个沙箱以继续使用这些文件。

使用通过创建或读取其资源名称获得的沙箱句柄。停止与[删除](/ai/sandboxes-api/cookbook/delete-a-cloud-sandbox)不同，删除会移除沙箱。

## 停止沙箱 {#1-stop-the-sandbox}

调用 stop 并等待停止状态。示例返回带有更新资源版本的句柄。

等待完成确认状态更改。超时意味着您的客户端停止等待；读取沙箱以了解操作是否完成。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const changed = await sandbox.stop({ idempotencyKey: requestId });
return changed.waitUntilStopped();
```

<details>
<summary>完整 TypeScript 示例：lifecycle/stop.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function stopSandbox(sandbox: Sandbox, requestId: string) {
  const changed = await sandbox.stop({ idempotencyKey: requestId });
  return changed.waitUntilStopped();
}
```

</details>

</TabItem>

</Tabs>

## 再次启动它 {#2-start-it-again}

不要重用版本早于停止的句柄。

启动已停止的沙箱并等待它运行。与停止一样，调用返回一个句柄。

不要假设停止之前的进程连接仍然可用。根据应用程序的需要[找到现有进程](/ai/sandboxes-api/cookbook/find-a-process-you-lost-track-of)或再次启动工作。

已停止的沙箱仍然存在。当您不再需要其磁盘时删除它，仅在不再需要其数据时清理单独的快照或卷。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const changed = await sandbox.start({ idempotencyKey: requestId });
return changed.waitUntilRunning();
```

<details>
<summary>完整 TypeScript 示例：lifecycle/start.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function startSandbox(sandbox: Sandbox, requestId: string) {
  const changed = await sandbox.start({ idempotencyKey: requestId });
  return changed.waitUntilRunning();
}
```

</details>

</TabItem>

</Tabs>
