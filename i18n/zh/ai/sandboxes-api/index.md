---
title: Docker Sandboxes API 和 SDK
description: 使用 Docker Sandboxes API 和 TypeScript SDK 以编程方式管理云沙箱。
---

# Docker Sandboxes API 和 SDK

使用 Docker Sandboxes API 从您的应用程序和自动化工作流中创建云沙箱、运行命令和传输文件。您还可以管理相关资源，包括镜像、快照、卷和密钥。

要试用它，请使用 TypeScript SDK [运行您的第一个云沙箱](/ai/sandboxes-api/get-started)。本教程使用一个捆绑的 kit，提供用于运行命令的 shell 环境。

## 激活云访问

要使用 API 或 SDK，请[激活 Docker Agentic Platform 订阅](/agentic-platform/signup#activate-cloud-access)。
使用相同的 Docker 账户来[验证您的应用程序](/ai/sandboxes-api/authentication)。

云计算费用与您的 Docker 订阅分开计费。有关详细信息，请参阅[计费](/agentic-platform/signup#billing)。

## 选择接口

在您的 JavaScript 或 TypeScript 应用程序中使用 TypeScript SDK。SDK 提供类型化的请求和响应，等待沙箱启动或停止，并处理文件传输和交互式进程。
请参阅[安装 SDK](/ai/sandboxes-api/install) 获取安装说明。

您也可以从任何语言或 HTTP 工具直接调用 REST API。
请参阅 [API 参考](/reference/api/sandboxes/latest/) 获取操作、请求字段、响应和可下载的 OpenAPI 规范。

要从终端运行代理，请参阅 [Docker Sandboxes](/ai/sandboxes/)。

## 浏览文档

- [SDK 实践指南](/ai/sandboxes-api/cookbook/)：遵循进程、文件、存储、网络和其他沙箱操作的示例。
- [API 概念](/ai/sandboxes-api/concepts)：选择 kit 或镜像，识别资源，并等待操作完成。
- [身份验证和授权](/ai/sandboxes-api/authentication)：验证请求并了解您的应用程序需要哪些权限。
- [错误和重试](/ai/sandboxes-api/errors)：处理失败并重试请求而不重复工作。
- [计算规格和限制](/ai/sandboxes-api/limits)：选择资源并处理账户配额和请求速率限制。
