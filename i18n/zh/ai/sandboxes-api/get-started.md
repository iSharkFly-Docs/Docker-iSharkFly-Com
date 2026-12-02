---
title: 运行您的第一个云沙箱
description: 使用 TypeScript SDK 创建云沙箱、运行命令并删除沙箱。
---

# 运行您的第一个云沙箱

使用 Docker Sandboxes TypeScript SDK 创建云沙箱、在其中运行命令并删除它。本教程使用捆绑的 `shell` kit 打印 `Hello from Docker Sandboxes`。您不需要 AI 代理或模型提供商 API 密钥来运行它。

## 前提条件

要完成本教程，您需要：

- 一个拥有有效 [Docker Agentic Platform 订阅](/agentic-platform/signup#activate-cloud-access)的 Docker 账户
- Node.js 20 或更高版本以及 npm

## 创建项目

创建一个目录并初始化 Node.js 项目：

```console
$ mkdir sandboxes-api-tutorial
$ cd sandboxes-api-tutorial
$ npm init --yes
$ npm pkg set type=module
```

安装 SDK 和 TypeScript 工具：

```console
$ npm install @docker/sandboxes
$ npm install --save-dev tsx typescript @types/node
```

## 创建并使用沙箱

Kit 为代理或工具提供沙箱的镜像和配置。`shell` kit 为此示例提供环境。

SDK 使用默认的 `small` 计算规格启动它：两个 CPU 和 4 GiB 内存。云计算费用计入您的订阅。有关其他规格，请参阅[计算规格和限制](/ai/sandboxes-api/limits)。

创建一个名为 `index.ts` 的文件，包含以下代码。程序提示您登录，创建沙箱，运行命令，然后删除沙箱。

```typescript
import { oauth, Sandboxes } from '@docker/sandboxes';

const client = new Sandboxes({
  auth: oauth({
    onVerification({ verificationUriComplete, verificationUri, userCode }) {
      console.log(`Open ${verificationUriComplete ?? verificationUri}`);
      console.log(`Verification code: ${userCode}`);
    },
  }),
});

try {
  const sandbox = await client.kits.launchAndWait('shell');
  console.log('Sandbox:', sandbox.name);

  const result = await sandbox.processes.run(
    { args: ['echo', 'Hello from Docker Sandboxes'] },
    { timeoutMs: 300_000 },
  );
  console.log(result.stdout.trim());

  const latest = await sandbox.refresh();
  const deleting = await latest.delete({ force: true });
  await deleting?.waitUntilDeleted();
  console.log('Deleted', sandbox.name);
} finally {
  await client.close();
}
```

`kits.launchAndWait` 创建沙箱并等待它运行。`processes.run` 运行命令并收集其输出。然后程序读取沙箱的最新状态，删除它，并等待删除完成。`force` 选项允许在沙箱运行时删除。

SDK 处理登录、访问令牌和到沙箱的连接。关闭客户端会释放其本地资源。

## 运行程序

使用 `tsx` 运行程序：

```console
$ npx tsx index.ts
```

打开打印的验证 URL 并使用拥有云订阅的 Docker 账户登录。登录后程序继续。成功时，它打印 `Hello from Docker Sandboxes`，然后确认沙箱删除。

对于 CI 作业和其他无人值守应用程序，请使用 [PAT 身份验证](/ai/sandboxes-api/authentication#authenticate-automation-with-a-pat)。

如果程序在打印沙箱名称后停止，请使用 `client.get(name)` 检索沙箱，并在完成后删除它。关闭客户端不会删除沙箱。

## 后续步骤

- 探索 [SDK 实践指南](/ai/sandboxes-api/cookbook/)，获取可在您的应用程序中使用的示例。
- 如果您使用克隆仓库或安装工具的 kit，请在使用其结果之前[等待 kit 设置](/ai/sandboxes-api/concepts#wait-for-kit-setup)。
- 阅读 [API 概念](/ai/sandboxes-api/concepts)了解资源名称、生命周期状态和支持的云选项。
- 在添加恢复逻辑之前，查看[错误和重试](/ai/sandboxes-api/errors)。
