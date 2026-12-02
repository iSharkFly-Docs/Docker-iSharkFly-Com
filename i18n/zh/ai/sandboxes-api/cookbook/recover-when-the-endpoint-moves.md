---
title: 当端点移动时恢复
description: 再次读取沙箱以了解其当前端点，然后通过为该端点构建的连接运行一个命令。
---

# 当端点移动时恢复

在重启或连接更改后刷新沙箱句柄。即使沙箱仍然具有相同的资源名称，保存的地址也可能变得过时。

从您的应用程序已经持有的句柄开始。保留其名称和 UID；不要用另一个沙箱的身份替换它们。

## 比较当前端点 {#1-compare-the-current-endpoint}

刷新句柄，然后比较新旧连接信息。SDK 在构建刷新的句柄时检查资源身份。

示例报告端点是否更改并返回刷新的句柄。将该句柄用于后续的进程和文件调用。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const current = await held.refresh();
const before = held.core.endpoint;
const after = current.core.endpoint;
return {
  moved:
    before?.uri !== after?.uri || before?.protocol !== after?.protocol,
  current,
};
```

<details>
<summary>完整 TypeScript 示例：rebind/detect.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function endpointMoved(held: Sandbox) {
  const current = await held.refresh();
  const before = held.core.endpoint;
  const after = current.core.endpoint;
  return {
    moved:
      before?.uri !== after?.uri || before?.protocol !== after?.protocol,
    current,
  };
}
```

</details>

</TabItem>

</Tabs>

## 通过刷新的句柄运行 {#2-run-through-the-refreshed-handle}

在打开新进程连接之前刷新。SDK 为当前端点获取适当的沙箱凭据；您的应用程序不需要将其 Docker 账户令牌传递到那里。

此示例在刷新后启动新工作。它不重放完成未知的命令。如果较早的命令可能仍在运行，请先[找到并重新连接到它](/ai/sandboxes-api/cookbook/find-a-process-you-lost-track-of)。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const current = await held.refresh();
return current.processes.run({ args }, { timeoutMs: 300_000 });
```

<details>
<summary>完整 TypeScript 示例：rebind/rebuild.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function runAndRebind(held: Sandbox, args: string[]) {
  const current = await held.refresh();
  return current.processes.run({ args }, { timeoutMs: 300_000 });
}
```

</details>

</TabItem>

</Tabs>
