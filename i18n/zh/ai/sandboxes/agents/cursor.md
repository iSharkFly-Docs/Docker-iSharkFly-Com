---
title: Cursor
description: |-
  在 Docker 沙盒中使用 Cursor，包括 API 密钥或代理管理的 OAuth 身份验证。
---

# Cursor

本页描述本地沙盒。有关云端行为和限制，请参阅[本地和云沙盒对比](/ai/sandboxes/cloud/local-vs-cloud)。

本指南涵盖沙盒环境中 Cursor 的身份验证、配置和使用。

官方文档：[Cursor CLI](https://cursor.com/cli)

## 快速开始

创建沙盒并为项目目录运行 Cursor：

```console
$ sbx run cursor ~/my-project
```

`sbx run` 默认将工作空间设置为当前目录：

```console
$ cd ~/my-project
$ sbx run cursor
```

要创建[无挂载沙盒](/ai/sandboxes/usage#choose-a-workspace)，使用不带工作空间路径的 `sbx create`，然后按名称附加。

## 身份验证

Cursor 支持两种身份验证方法：API 密钥或 OAuth。

**API 密钥**：使用[存储密钥](/ai/sandboxes/configuration/credentials#stored-secrets)存储您的 Cursor API 密钥：

```console
$ sbx secret set cursor
```

**OAuth**：如果未设置 API 密钥，Cursor 会在首次运行时提示您交互式登录。代理拦截与 `api2.cursor.sh/auth/poll` 的令牌交换，因此凭证由主机管理，不会存储在沙盒内。

## 配置

沙盒不会从主机获取用户级配置，如 `~/.cursor`。只有工作目录中的项目级配置在沙盒内可用。有关变通方法，请参阅[为什么沙盒不使用我的用户级代理配置？](/ai/sandboxes/faq#why-doesnt-the-sandbox-use-my-user-level-agent-configuration)

Cursor 从工作空间读取 `AGENTS.md` 以获取代理特定的说明。

### 默认启动命令

如果没有额外参数，沙盒运行：

```text
cursor-agent --yolo
```

当第一个参数本身是标志（以 `-` 开头）时，`--` 之后的参数会添加到默认标志之后，因此 `--yolo` 被保留：

```console
$ sbx run --name <sandbox-name> -- -p "refactor this"   # 运行 cursor-agent --yolo -p "refactor this"
```

有关提示和子命令，请参阅[向代理传递参数](/ai/sandboxes/usage#pass-arguments-to-an-agent)。

## 基础镜像

模板：`docker/sandbox-templates:cursor-agent-docker`

预配置了 HTTP/1.1 和代理流量的服务器发送事件，以便请求通过主机代理流动。身份验证状态在沙盒重启后持久化。

请参阅[自定义](/ai/sandboxes/customize/)以预安装工具或自定义此环境。
