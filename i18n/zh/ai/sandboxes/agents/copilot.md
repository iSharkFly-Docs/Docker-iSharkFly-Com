---
title: Copilot
description: |-
  在 Docker 沙盒中使用 GitHub Copilot，包括 GitHub 令牌身份验证和受信任文件夹配置。
---

# Copilot

本页描述本地沙盒。有关云端行为和限制，请参阅[本地和云沙盒对比](/ai/sandboxes/cloud/local-vs-cloud)。

本指南涵盖沙盒环境中 GitHub Copilot 的身份验证、配置和使用。

官方文档：[GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli)

## 快速开始

创建沙盒并为项目目录运行 Copilot：

```console
$ sbx run copilot ~/my-project
```

工作空间参数是可选的，默认为当前目录：

```console
$ cd ~/my-project
$ sbx run copilot
```

## 身份验证

Copilot 需要具有 Copilot 访问权限的 GitHub 令牌。使用[存储密钥](/ai/sandboxes/configuration/credentials#stored-secrets)存储您的令牌：

```console
$ sbx secret set github --command 'gh auth token'
```

## 配置

沙盒不会从主机获取用户级配置。只有工作目录中的项目级配置在沙盒内可用。有关变通方法，请参阅[为什么沙盒不使用我的用户级代理配置？](/ai/sandboxes/faq#why-doesnt-the-sandbox-use-my-user-level-agent-configuration)

Copilot 默认配置为信任工作空间目录，因此它对工作空间文件的操作无需重复确认。

### 默认启动命令

如果没有额外参数，沙盒运行：

```text
copilot --yolo
```

当第一个参数本身是标志（以 `-` 开头）时，`--` 之后的参数会添加到默认标志之后，因此 `--yolo` 被保留：

```console
$ sbx run copilot -- -p "review this PR"   # 运行 copilot --yolo -p "review this PR"
```

有关提示和子命令，请参阅[向代理传递参数](/ai/sandboxes/usage#pass-arguments-to-an-agent)。

## 基础镜像

模板：`docker/sandbox-templates:copilot`

预配置为信任工作空间目录。

请参阅[自定义](/ai/sandboxes/customize/)以预安装工具或自定义此环境。
