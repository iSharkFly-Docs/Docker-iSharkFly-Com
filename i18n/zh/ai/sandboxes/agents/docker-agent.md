---
title: Docker Agent
description: |-
  在 Docker 沙盒中使用 Docker Agent，支持 OpenAI、Anthropic 等多提供商身份验证。
---

# Docker Agent

本页描述本地沙盒。有关云端行为和限制，请参阅[本地和云沙盒对比](/ai/sandboxes/cloud/local-vs-cloud)。

官方文档：[Docker Agent](/ai/docker-agent/)

## 快速开始

创建沙盒并为项目目录运行 Docker Agent：

```console
$ sbx run docker-agent ~/my-project
```

`sbx run docker-agent` 默认将工作空间设置为当前目录，因此您可以从项目内部运行它。

要创建[无挂载沙盒](/ai/sandboxes/usage#choose-a-workspace)，使用不带工作空间路径的 `sbx create`，然后按名称附加。

## 身份验证

Docker Agent 支持多个提供商。使用[存储密钥](/ai/sandboxes/configuration/credentials#stored-secrets)存储您要使用的提供商的密钥：

```console
$ sbx secret set openai
$ sbx secret set anthropic
$ sbx secret set google
$ sbx secret set xai
$ sbx secret set nebius
$ sbx secret set mistral
$ sbx secret set openrouter
```

您只需要配置要使用的提供商。Docker Agent 检测可用的凭证并将请求路由到适当的提供商。

## 配置

沙盒不会从主机获取用户级配置。只有工作目录中的项目级配置在沙盒内可用。有关变通方法，请参阅[为什么沙盒不使用我的用户级代理配置？](/ai/sandboxes/faq#why-doesnt-the-sandbox-use-my-user-level-agent-configuration)

### 默认启动命令

如果没有额外参数，沙盒运行：

```text
docker-agent run --yolo
```

要传递标志、提示或配置文件，请参阅[向代理传递参数](/ai/sandboxes/usage#pass-arguments-to-an-agent)。

## 基础镜像

沙盒使用 `docker/sandbox-templates:docker-agent`。请参阅[基础镜像](/ai/sandboxes/customize/author/base-images)以在此基础上构建您自己的镜像。
