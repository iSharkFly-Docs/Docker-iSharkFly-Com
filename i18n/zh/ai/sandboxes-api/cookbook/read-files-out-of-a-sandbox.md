---
title: 从沙箱读取文件
description: 列出正在运行的云沙箱中的目录，将文件下载到内存中，然后在其中移动或删除路径。
---

# 从沙箱读取文件

读取构建结果、检查项目文件或在删除沙箱之前复制数据。从正在运行的沙箱句柄和其中的绝对路径开始。

示例将内容返回到您的应用程序。要将其保留在您的机器上，请将接收到的字节写入本地文件。

## 列出目录 {#1-list-a-directory}

通过文件集合的迭代器遍历目录。它跟随分页并返回条目。列表给出元数据，不是文件内容。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.files.all(path).collect();
```

<details>
<summary>完整 TypeScript 示例：download/list.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function listDirectory(sandbox: Sandbox, path: string) {
  return sandbox.files.all(path).collect();
}
```

</details>

</TabItem>

</Tabs>

## 读取小文本文件 {#2-read-a-small-text-file}

对于要在内存中的文本使用有界读取助手。示例将读取限制为一 MiB。选择适合您应用程序内存预算的界限，或将较大的文件作为流下载。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.files.read(path, {
  encoding: 'utf8',
  maxBytes: 1024 * 1024,
});
```

<details>
<summary>完整 TypeScript 示例：download/read.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function readFile(sandbox: Sandbox, path: string) {
  return sandbox.files.read(path, {
    encoding: 'utf8',
    maxBytes: 1024 * 1024,
  });
}
```

</details>

</TabItem>

</Tabs>

## 检查路径 {#3-inspect-a-path}

在决定是否下载、移动或删除路径之前读取元数据。成功的元数据读取不会保留文件：另一个进程之后可能会更改它。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.files.stat(path);
```

<details>
<summary>完整 TypeScript 示例：download/stat.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function statFile(sandbox: Sandbox, path: string) {
  return sandbox.files.stat(path);
}
```

</details>

</TabItem>

</Tabs>

## 以流形式下载文件 {#4-download-a-file-as-a-stream}

传递沙箱路径和消费字节的回调或写入器。示例在完成或失败时关闭传输。

仅当下载成功结束时才将其视为完成。如果中途失败，请在重试之前丢弃或单独识别部分本地文件。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const download = await sandbox.files.download(path);
try {
  for await (const chunk of download) write(chunk);
} finally {
  await download.close();
}
```

<details>
<summary>完整 TypeScript 示例：download/download.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function downloadFiles(
  sandbox: Sandbox,
  path: string,
  write: (bytes: Uint8Array) => void,
) {
  const download = await sandbox.files.download(path);
  try {
    for await (const chunk of download) write(chunk);
  } finally {
    await download.close();
  }
}
```

</details>

</TabItem>

</Tabs>

## 移动路径 {#5-move-a-path}

传递当前路径和目标。这在沙箱内移动数据；它不会将任何内容下载到您的计算机。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
await sandbox.files.move(from, to);
```

<details>
<summary>完整 TypeScript 示例：download/move.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function movePath(
  sandbox: Sandbox,
  from: string,
  to: string,
) {
  await sandbox.files.move(from, to);
}
```

</details>

</TabItem>

</Tabs>

## 删除路径 {#6-remove-a-path}

删除文件，或为目录树启用递归删除。检查结果中的失败路径而不是假设每个请求的删除都成功。

递归删除是破坏性的。将用户提供的路径限制在您的应用程序拥有的目录中。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
const result = await sandbox.files.remove(path, { recursive });
if (result.failedPath)
  throw new Error(`Remove ${path} stopped at ${result.failedPath}`);
```

<details>
<summary>完整 TypeScript 示例：download/remove.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function removePath(
  sandbox: Sandbox,
  path: string,
  recursive: boolean,
) {
  const result = await sandbox.files.remove(path, { recursive });
  if (result.failedPath)
    throw new Error(`Remove ${path} stopped at ${result.failedPath}`);
}
```

</details>

</TabItem>

</Tabs>
