---
title: 安装 Docker Sandboxes SDK
description: 在您的 JavaScript 或 TypeScript 应用程序中安装并使用 Docker Sandboxes SDK。
---

# 安装 Docker Sandboxes SDK

使用 Docker Sandboxes SDK 从 JavaScript 或 TypeScript 创建和管理云沙箱。SDK 包含运行命令、传输文件以及等待沙箱启动或停止的方法。

您不需要 Docker CLI 来使用 SDK。

## 安装 SDK

使用 Node.js 20 或更高版本，在您的项目中安装 SDK：

```console
$ npm install @docker/sandboxes
```

从 `@docker/sandboxes` 导入 `Sandboxes`。

## 连接到 Cloud Sandboxes

在连接之前，为您的 Docker 账户[激活 Docker Agentic Platform 订阅](/agentic-platform/signup#activate-cloud-access)。

为交互式使用配置您的客户端使用浏览器登录，或为自动化配置使用个人访问令牌。SDK 提供服务 URL 并管理访问令牌。有关设置说明，请参阅[身份验证和授权](/ai/sandboxes-api/authentication)。

按照[运行您的第一个云沙箱](/ai/sandboxes-api/get-started)获取创建沙箱、运行命令并删除它的完整 TypeScript 示例。
