---
title: Codex
description: |-
  在 Docker 沙盒中使用 OpenAI Codex，包括 API 密钥身份验证和 YOLO 模式配置。
---

# Codex

本页描述本地沙盒。有关云端行为和限制，请参阅[本地和云沙盒对比](/ai/sandboxes/cloud/local-vs-cloud)。

本指南涵盖沙盒环境中 Codex 的身份验证、配置和使用。

官方文档：[Codex CLI](https://developers.openai.com/codex/cli)

## 快速开始

创建沙盒并为项目目录运行 Codex：

```console
$ sbx run codex ~/my-project
```

`sbx run` 默认将工作空间设置为当前目录：

```console
$ cd ~/my-project
$ sbx run codex
```

要创建[无挂载沙盒](/ai/sandboxes/usage#choose-a-workspace)，使用不带工作空间路径的 `sbx create`，然后按名称附加。

## 在删除沙盒后保留对话

要在删除和重新创建本地沙盒时保留 Codex 对话，请在创建沙盒时添加其会话混入。有关命令和恢复对话的步骤，请参阅[保留 Claude Code 和 Codex 对话](/ai/sandboxes/customize/use-kits#preserve-claude-code-and-codex-conversations)。

## 身份验证

对于默认的 OpenAI 模型，如果您尚未存储 OpenAI 凭证，`sbx run codex` 会提示您在主机上进行身份验证。身份验证在启动沙盒之前进行，因此凭证永远不会在沙盒内暴露。

要提前设置身份验证，请选择以下方法之一。

**OAuth**：在主机上启动 OAuth 流程：

```console
$ sbx secret set openai --oauth
```

这会打开浏览器窗口进行身份验证，并将生成的令牌存储在您的操作系统钥匙链中。OAuth 流程在主机上运行，而不是在沙盒内，因此基于浏览器的身份验证无需任何额外设置即可工作。

**API 密钥**：使用[存储密钥](/ai/sandboxes/configuration/credentials#stored-secrets)存储您的 OpenAI API 密钥：

```console
$ sbx secret set openai
```

有关更多详细信息，请参阅[凭证](/ai/sandboxes/configuration/credentials)。

## 模型选择

要将 Codex 与本地模型或其他推理提供商一起使用，请参阅[使用本地和托管模型](/ai/sandboxes/configuration/models)。

## 配置

沙盒不会从主机获取用户级配置，如 `~/.codex`。只有工作目录中的项目级配置在沙盒内可用。有关变通方法，请参阅[为什么沙盒不使用我的用户级代理配置？](/ai/sandboxes/faq#why-doesnt-the-sandbox-use-my-user-level-agent-configuration)

### 默认启动命令

如果没有额外参数，沙盒运行：

```text
codex --dangerously-bypass-approvals-and-sandbox
```

要在传递提示时保持绕过模式，请先放置标志：

```console
$ sbx run --name <sandbox-name> -- --dangerously-bypass-approvals-and-sandbox "fix the build"
```

有关参数转发规则，请参阅[向代理传递参数](/ai/sandboxes/usage#pass-arguments-to-an-agent)。

## 基础镜像

模板：`docker/sandbox-templates:codex`

请参阅[自定义](/ai/sandboxes/customize/)以预安装工具或自定义此环境。
