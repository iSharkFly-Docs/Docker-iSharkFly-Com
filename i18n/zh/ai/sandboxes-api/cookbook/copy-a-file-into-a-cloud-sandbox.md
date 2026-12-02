---
title: 将文件复制到云沙箱
description: 在正在运行的云沙箱内创建目录，从内存将一个文件写入其中，并读取写入报告的大小。
---

# 将文件复制到云沙箱

将项目文件、脚本或输入数据发送到正在运行的沙箱。使用其文件集合而不是将大文件内容放入命令参数中。

您需要来自[您的第一个沙箱](/ai/sandboxes-api/cookbook/create-your-first-sandbox)的沙箱句柄和绝对目标路径。这些示例中的路径在沙箱内部，不在您的计算机上。

## 创建目标目录 {#1-create-the-destination-directory}

使用所需的权限模式创建目标目录。示例还创建缺失的父目录。

选择工作负载需要的最窄权限。请记住，文件的内容和其可执行权限是单独的设置。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
await sandbox.files.mkdir(path, { mode, parents: true });
```

<details>
<summary>完整 TypeScript 示例：upload/mkdir.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function makeDirectory(
  sandbox: Sandbox,
  path: string,
  mode: number,
) {
  await sandbox.files.mkdir(path, { mode, parents: true });
}
```

</details>

</TabItem>

</Tabs>

## 写入小文本文件 {#2-write-a-small-text-file}

对已作为字符串保存的配置文件或短脚本使用 write 助手。传递其目标路径和内容。对于二进制数据或流式传输，请改用 upload。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
return sandbox.files.write(path, content);
```

<details>
<summary>完整 TypeScript 示例：upload/write.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function writeFile(
  sandbox: Sandbox,
  path: string,
  content: string,
) {
  return sandbox.files.write(path, content);
}
```

</details>

</TabItem>

</Tabs>

## 上传文件内容 {#3-upload-file-content}

将字节上传到目标并在之后读取其元数据。示例接受来自您应用程序的内容；如果那是您的来源，请先读取本地文件。

当可执行或受限权限很重要时，明确选择文件模式。失败的上传可能已经写入了一些数据。如果替换其内容不安全，请在重试之前检查目标。

接下来，[运行命令](/ai/sandboxes-api/cookbook/run-your-first-command)读取该文件，或[读回它](/ai/sandboxes-api/cookbook/read-files-out-of-a-sandbox)以验证内容。

<Tabs :tabs="[{label:'TypeScript',value:'TypeScript'}]">

<TabItem value="TypeScript">

```typescript
await sandbox.files.upload(path, content, { mode });
return (await sandbox.files.stat(path)).info;
```

<details>
<summary>完整 TypeScript 示例：upload/upload.ts</summary>

```typescript
import type { Sandbox } from '@docker/sandboxes';

export async function uploadFile(
  sandbox: Sandbox,
  path: string,
  content: Uint8Array,
  mode: number,
) {
  await sandbox.files.upload(path, content, { mode });
  return (await sandbox.files.stat(path)).info;
}
```

</details>

</TabItem>

</Tabs>
