---
title: 删除云沙箱
description: 删除您已读取的沙箱并等待它消失，可以选择覆盖基于其当前状态的拒绝。
---

# 删除云沙箱

当工作完成时删除沙箱。删除会移除其进程和沙箱本地文件，因此请先下载结果或保存快照。

使用从创建或读取其资源名称获得的当前沙箱句柄。关闭 SDK 客户端不会删除沙箱。

## 删除并等待 {#1-delete-and-wait}

通过沙箱句柄删除，然后等待沙箱不存在。删除可以终止正在运行的工作。如果您选择先[停止沙箱](/ai/sandboxes-api/cookbook/stop-and-restart-a-sandbox)，请等待该转换完成后再删除它：在停止或恢复期间删除可能会被拒绝。

示例接受幂等性密钥和等待截止日期。其可选的 force 设置在服务否则会拒绝沙箱状态时请求删除。它不保证每种状态都可以立即删除；处理拒绝而不是假设清理成功。

句柄提供它读取的资源版本。当操作返回更新的句柄时，保留该句柄用于下一个操作；旧句柄不会自行更新。

如果删除因资源版本更改而失败，请调用 `refresh()`。检查返回的句柄并决定删除是否仍然适当。刷新不会更改原始句柄，因此在返回的句柄上调用 delete。如果您提供幂等性密钥，请使用新密钥：删除刷新的版本是一个新的逻辑操作，不是被拒绝请求的重试。

如果等待超时，请再次读取沙箱以检查其状态。保留其名称以便在需要时重试清理。重复已完成的删除是安全的。

单独的资源（如卷、快照和存储的密钥）有自己的生命周期。仅在没有东西仍然需要它们时才删除它们。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const deleting = await sandbox.delete(
  { force },
  { idempotencyKey: requestId },
);
if (deleting) await deleting.waitUntilDeleted({ timeoutMs });
```

<details>
<summary>完整 TypeScript 示例：removal/delete.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function deleteSandbox(
  sandbox: Sandbox,
  requestId: string,
  force = false,
  timeoutMs = 300_000,
) {
  const deleting = await sandbox.delete(
    { force },
    { idempotencyKey: requestId },
  );
  if (deleting) await deleting.waitUntilDeleted({ timeoutMs });
}
```

</details>

</TabItem>

</Tabs>
