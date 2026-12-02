---
title: OpenCode
description: |-
  在 Docker 沙盒中使用 OpenCode，支持多提供商身份验证和 TUI 界面用于 AI 开发。
---

# OpenCode

本页描述本地沙盒。有关云端行为和限制，请参阅[本地和云沙盒对比](/ai/sandboxes/cloud/local-vs-cloud)。

本指南涵盖沙盒环境中 OpenCode 的身份验证、配置和使用。

官方文档：[OpenCode](https://opencode.ai/docs)

## 快速开始

创建沙盒并为项目目录运行 OpenCode：

```console
$ sbx run opencode ~/my-project
```

`sbx run` 默认将工作空间设置为当前目录：

```console
$ cd ~/my-project
$ sbx run opencode
```

要创建[无挂载沙盒](/ai/sandboxes/usage#choose-a-workspace)，使用不带工作空间路径的 `sbx create`，然后按名称附加。

OpenCode 启动一个 TUI（文本用户界面），您可以在其中选择首选的 LLM 提供商并与代理交互。

## 身份验证

OpenCode 支持多个提供商。使用[存储密钥](/ai/sandboxes/configuration/credentials#stored-secrets)存储您要使用的提供商的密钥：

```console
$ sbx secret set openai
$ sbx secret set anthropic
$ sbx secret set google
$ sbx secret set xai
$ sbx secret set groq
$ sbx secret set aws
$ sbx secret set openrouter
```

您只需要配置要使用的提供商。OpenCode 检测可用的凭证并在 TUI 中提供这些提供商。

### GitHub Copilot

要在 OpenCode 中使用 GitHub Copilot 模型，请为具有 Copilot 访问权限的账户配置 [GitHub 凭证](/ai/sandboxes/configuration/credentials#github-token)。当 OpenCode 启动时，Docker 沙盒使用该凭证配置其 GitHub Copilot 提供商。您不需要在 OpenCode 内单独进行设备登录。

### OpenCode Zen API 密钥

OpenCode Zen API 密钥不是 `sbx secret set` 支持的内置 OpenCode 凭证的一部分。要使用 OpenCode Zen API 密钥，请将其存储为[自定义密钥](/ai/sandboxes/configuration/credentials#custom-secrets)：

在主机上设置 `OPENCODE_API_KEY` 环境变量，然后存储它：

```console
$ printf '%s' "$OPENCODE_API_KEY" | sbx secret set-custom \
    --host opencode.ai \
    --env OPENCODE_API_KEY \
    --value-stdin
```

自定义密钥将真实密钥保留在主机密钥存储中。沙盒接收 `OPENCODE_API_KEY` 作为占位符，主机端代理在对 `opencode.ai` 的请求中用真实密钥替换该占位符。

OpenCode Zen 还需要对 `opencode.ai` 的网络访问：

```console
$ sbx policy allow network opencode.ai:443
```

如果您添加全局自定义密钥，请重新创建现有的 OpenCode 沙盒，以便新环境变量在沙盒内可用。

## 模型选择

要使用 `sbx run --model` 选择本地模型或推理端点，请参阅[使用本地和托管模型](/ai/sandboxes/configuration/models)。

当您使用 `--model` 时，模型支持的思考级别作为 OpenCode 变体可用。按 Ctrl+T 在它们之间循环。

## 配置

沙盒不会从主机获取用户级配置。只有工作目录中的项目级配置在沙盒内可用。有关变通方法，请参阅[为什么沙盒不使用我的用户级代理配置？](/ai/sandboxes/faq#why-doesnt-the-sandbox-use-my-user-level-agent-configuration)

OpenCode 使用 TUI 界面，不需要大量的配置文件。代理在启动时提示您选择提供商，您可以在会话期间切换提供商。

### 默认启动命令

沙盒运行 `opencode`，没有隐式标志。`--` 之后的参数直接传递。例如，要恢复现有会话：

```console
$ sbx run --name <sandbox-name> -- -s <session-id>
```

### TUI 模式

OpenCode 默认以 TUI 模式启动。界面显示：

- 可用的 LLM 提供商（基于配置的凭证）
- 当前对话历史
- 文件操作和工具使用
- 实时代理响应

使用键盘快捷键导航界面并与代理交互。

## 基础镜像

模板：`docker/sandbox-templates:opencode`

OpenCode 支持多个 LLM 提供商，通过沙盒代理自动注入凭证。

请参阅[自定义](/ai/sandboxes/customize/)以预安装工具或自定义此环境。
