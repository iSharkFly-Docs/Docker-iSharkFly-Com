---
title: Droid
description: 在 Docker 沙盒中使用 Droid，支持 API 密钥或 OAuth 身份验证。
---

# Droid

本页描述本地沙盒。有关云端行为和限制，请参阅[本地和云沙盒对比](/ai/sandboxes/cloud/local-vs-cloud)。

本指南涵盖沙盒环境中 Droid（Factory 的 AI 编程代理）的身份验证、配置和使用。

官方文档：[Droid](https://docs.factory.ai/)

## 快速开始

创建沙盒并为项目目录运行 Droid：

```console
$ sbx run droid ~/my-project
```

工作空间参数是可选的，默认为当前目录：

```console
$ cd ~/my-project
$ sbx run droid
```

## 身份验证

Droid 需要 [Factory 账户](https://factory.ai)。两种身份验证方法都会直接向 Factory 的服务进行身份验证——与您提供模型提供商密钥的其他代理不同，Factory 通过您的 Factory 账户管理模型访问。

**API 密钥**：使用[存储密钥](/ai/sandboxes/configuration/credentials#stored-secrets)存储您的 Factory API 密钥：

```console
$ sbx secret set droid
```

**OAuth**：如果未设置 API 密钥，Droid 会在首次运行时提示您交互式进行身份验证。代理处理 OAuth 流程，因此凭证不会存储在沙盒内。

## 配置

沙盒不会从主机获取用户级配置。只有工作目录中的项目级配置在沙盒内可用。有关变通方法，请参阅[为什么沙盒不使用我的用户级代理配置？](/ai/sandboxes/faq#why-doesnt-the-sandbox-use-my-user-level-agent-configuration)

### 默认启动命令

沙盒运行 `droid`，没有隐式标志。`--` 之后的参数直接传递：

```console
$ sbx run droid -- exec "fix the build"
```

## 基础镜像

模板：`docker/sandbox-templates:droid-docker`

预配置为无需批准提示运行。身份验证状态在沙盒重启后持久化。

请参阅[自定义](/ai/sandboxes/customize/)以预安装工具或自定义此环境。
