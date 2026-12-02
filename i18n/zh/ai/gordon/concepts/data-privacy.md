---
title: 数据隐私与 Gordon
description: Gordon 如何处理您的数据以及收集哪些信息
---

# 数据隐私与 Gordon

> **要求：** Docker Desktop [4.74.0](/desktop/release-notes#4740) 或更高版本

本页解释 Gordon 访问哪些数据、如何使用这些数据以及有哪些隐私保护措施。

## Gordon 访问哪些数据

当您使用 Gordon 时，它访问的数据取决于您的查询和配置。

### 本地文件

当您使用 `docker ai` 命令时，Gordon 可以访问您系统上的文件和目录。
工作目录设置文件操作的默认上下文。

在 Docker Desktop 中，如果您在 Gordon 视图中询问特定文件或目录，
系统会提示您选择相关上下文。

### 本地镜像

Gordon 与 Docker Desktop 集成，可以查看本地镜像存储中的所有镜像。
这包括您已构建或从注册表拉取的镜像。

### Docker 环境

Gordon 可以访问您的 Docker 守护进程状态，包括：

- 正在运行和已停止的容器
- 容器日志和配置
- 镜像和镜像层
- 卷和网络
- 构建缓存

## 数据保留策略

Gordon 的数据保留因您的 Docker 订阅而异：

### Docker Pro、Team 和 Business

Docker 及其 AI 提供商不会保留您 Gordon 会话的任何输入或输出。
您的查询、Gordon 的响应以及处理的任何代码或文件都不会被存储。
这适用于 Docker Pro、Team 和 Business 订阅。

### Docker Personal

匿名对话线程存储 5 天，以帮助保证服务质量和打击滥用。
作为对话历史记录的一部分，会保留各个查询和响应。

### 所有 Docker 订阅

数据永远不会用于训练 AI 模型或与第三方共享。
传输到 Gordon 后端的所有数据在传输过程中都是加密的。
Docker 的第三方 AI 提供商根据零数据保留协议处理请求：
它们不存储您的提示或 Gordon 的响应。

## 敏感数据保护

Gordon 使用 [portcullis](https://github.com/docker/portcullis)（Docker 的开源
编辑库）自动检测并编辑您请求中的密钥和其他敏感材料。
涵盖约 240 种模式，包括：

- 云提供商凭据（AWS、GCP、Azure 等）
- API 令牌（GitHub、GitLab、Docker Hub、Slack、OpenAI、Stripe 等）
- PEM 私钥和 JWT
- 数据库连接字符串密码
- 支付卡号、IBAN 和美国社会安全号码

检测到的值在处理您的请求之前会被替换为 `[REDACTED]`。

## 数据安全

您的数据通过传输中加密来保护。对于 Docker Pro、Team 和 Business 订阅，
不会进行持久存储——Gordon 处理您的请求并立即丢弃数据。

## 组织数据策略

对于 Business 订阅，管理员可以使用设置管理为其组织启用或禁用 Gordon。
在启用 Gordon 之前，请检查您组织的数据处理要求。

配置详情请参阅[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)。

## 禁用 Gordon

您可以随时禁用 Gordon：

个人用户：

1. 打开 Docker Desktop 设置。
2. 导航到 **AI** 部分。
3. 取消选中**启用 Gordon**选项。
4. 选择**应用**。

Business 组织：

管理员可以使用设置管理为整个组织禁用 Gordon。
详情请参阅[设置管理](/desktop/enterprise/hardened-desktop/settings-management/)。

## 隐私问题

有关 Docker 隐私实践的问题：

- 查看 [Docker 隐私政策](https://www.docker.com/legal/privacy/)
- 阅读 [Docker 订阅服务协议](https://www.docker.com/legal/docker-subscription-service-agreement/)
- 联系 Docker 支持以解决具体问题
