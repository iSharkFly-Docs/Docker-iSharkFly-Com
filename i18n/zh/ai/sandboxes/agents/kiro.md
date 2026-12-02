---
title: Kiro
description: |-
  在 Docker 沙盒中使用 Kiro，通过设备流身份验证进行交互式 AI 辅助开发。
---

# Kiro

本页描述本地沙盒。有关云端行为和限制，请参阅[本地和云沙盒对比](/ai/sandboxes/cloud/local-vs-cloud)。

本指南涵盖沙盒环境中 Kiro 的身份验证、配置和使用。

官方文档：[Kiro CLI](https://kiro.dev/docs/cli/)

## 快速开始

创建沙盒并为项目目录运行 Kiro：

```console
$ sbx run kiro ~/my-project
```

工作空间参数是可选的，默认为当前目录：

```console
$ cd ~/my-project
$ sbx run kiro
```

首次运行时，Kiro 会提示您使用设备流进行身份验证。

## 身份验证

Kiro 使用设备流身份验证，需要通过 Web 浏览器进行交互式登录。此方法提供安全的身份验证，而无需直接存储 API 密钥。

### 设备流登录

首次运行 Kiro 时，它会提示您进行身份验证：

1. Kiro 显示一个 URL 和验证码
2. 在 Web 浏览器中打开该 URL
3. 输入验证码
4. 在浏览器中完成身份验证流程
5. 返回终端 - Kiro 自动继续

身份验证会话在沙盒中持久化，除非您销毁并重新创建沙盒，否则不需要重复登录。

### 手动登录

要在运行中的沙盒中手动触发登录流程，使用 `sbx exec` 直接运行 Kiro：

```console
$ sbx exec -it <sandbox-name> kiro-cli login --use-device-flow
```

此命令启动设备流身份验证而不启动编码会话。

### 身份验证持久化

Kiro 将身份验证状态存储在沙盒内的 `~/.local/share/kiro-cli/data.sqlite3` 中。只要沙盒存在，此数据库就会持久化。如果您销毁沙盒，当您重新创建它时需要再次进行身份验证。

## 配置

沙盒不会从主机获取用户级配置。只有工作目录中的项目级配置在沙盒内可用。有关变通方法，请参阅[为什么沙盒不使用我的用户级代理配置？](/ai/sandboxes/faq#why-doesnt-the-sandbox-use-my-user-level-agent-configuration)

Kiro 需要最少的配置。代理默认以信任所有工具模式运行，这使其可以执行命令而无需重复的批准提示。

### 默认启动命令

如果没有额外参数，沙盒运行：

```text
kiro-cli chat --trust-all-tools
```

Kiro 镜像在其 `ENTRYPOINT` 中存储 `chat --trust-all-tools`，因此转发的参数保留该前缀。直接传递提示而不重复 `chat`：

```console
$ sbx run kiro -- "explain this project"
```

这会运行 `kiro-cli chat --trust-all-tools "explain this project"`。您也可以传递标志，如 `sbx run kiro -- --resume`。

要运行不同的 Kiro 子命令，请在运行中的沙盒中使用 `sbx exec`，如[手动登录](#manual-login)中所示。

## 基础镜像

模板：`docker/sandbox-templates:kiro`

身份验证状态在沙盒重启后持久化。

请参阅[自定义](/ai/sandboxes/customize/)以预安装工具或自定义此环境。
