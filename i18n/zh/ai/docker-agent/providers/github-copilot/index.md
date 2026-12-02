---
title: GitHub Copilot
description: 通过您的 GitHub 订阅在 Docker Agent 中使用 GitHub Copilot 托管的模型（GPT-4o、Claude、Gemini 等）。
---

# GitHub Copilot

_通过您现有的 GitHub 订阅在 Docker Agent 中使用 GitHub Copilot 托管的模型。_

## 概述

GitHub Copilot 在 `https://api.githubcopilot.com` 公开 OpenAI 兼容的 Chat Completions API。Docker Agent 内置支持它作为 `github-copilot` 提供商，因此任何拥有付费 GitHub Copilot 订阅的用户都可以从 Docker Agent 重用他们的权益。

## 先决条件

- 活跃的 **GitHub Copilot** 订阅（Individual、Business 或 Enterprise）。
- 具有 `copilot` 范围的**个人访问令牌**，导出为 `GITHUB_TOKEN` 或 `GH_TOKEN`。如果两者都设置，`GITHUB_TOKEN` 优先。

```bash
export GITHUB_TOKEN="ghp_..."
```

## 运行评估

评估用例（`docker agent eval`）在隔离容器中运行。与专用提供商 API 密钥不同，`GITHUB_TOKEN` 和 `GH_TOKEN` **不会**自动转发到评估容器中，因为 GitHub 令牌授予的访问范围远比模型 API 密钥广泛。显式传递令牌：

```bash
docker agent eval agent.yaml ./evals -e GITHUB_TOKEN
```

有关详细信息，包括 `--env-from-file` 的行为，请参阅[评估](/ai/docker-agent/features/evaluation/#provider-credentials)。

## 配置

### 内联

```yaml
agents:
  root:
    model: github-copilot/gpt-5.6-sol
    instruction: 你是一个有帮助的助手。
```

### 命名模型

```yaml
models:
  copilot:
    provider: github-copilot
    model: gpt-5.6-sol
    temperature: 0.7
    max_tokens: 4000

agents:
  root:
    model: copilot
```

## 可用模型

您可以调用的确切模型集取决于您的 Copilot 计划。今天最常用的模型是：

| 模型               | 最适合                              |
| -------------------- | -------------------------------------- |
| `gpt-5.6-sol`       | 多模态，平衡性能    |
| `gpt-5.6-terra`     | 快速且便宜                      |
| `claude-sonnet-5`   | 强编码和分析          |
| `gemini-3.5-flash`  | Google 的模型，大上下文       |
| `grok-4.5`          | xAI 专注于推理的模型       |

查看 [GitHub Copilot 文档](https://docs.github.com/en/copilot)了解当前模型列表。

## `Copilot-Integration-Id` 头

GitHub 的 Copilot API 拒绝不携带 `Copilot-Integration-Id` 头的请求，返回 `Bad Request` 错误。Docker Agent 自动为 `github-copilot` 提供商发送 `copilot-developer-cli`，因此基于 PAT 的使用可以开箱即用。

我们特别选择了 `copilot-developer-cli`（而不是例如 `vscode-chat`），因为它是 Copilot API 对 **OAuth 令牌和个人访问令牌**都接受的集成 ID。大多数 Docker Agent 用户使用导出为 `GITHUB_TOKEN` 的 PAT 进行身份验证，而 `vscode-chat` 对这些令牌被拒绝。

如果您需要发送不同的集成 ID — 例如您的组织允许列表特定值 — 您可以通过 `provider_opts.http_headers` 覆盖它：

```yaml
models:
  copilot:
    provider: github-copilot
    model: gpt-5.6-sol
    provider_opts:
      http_headers:
        Copilot-Integration-Id: my-custom-integration
```

头名称不区分大小写匹配，因此 `copilot-integration-id` 也可以工作。

## Chat Completions vs. Responses API

GitHub Copilot 在两个端点后面代理 OpenAI 模型：旧版 `/chat/completions` 和较新的 `/responses`。较新的模型（`gpt-5` 系列、Codex 变体等）仅通过 `/responses` 提供服务，并以 `400 Bad Request` 拒绝 `/chat/completions`。Docker Agent 按模型自动选择正确的端点，因此在常见情况下不需要配置。

如果您需要强制使用其中之一，显式设置 `api_type`：

```yaml
models:
  copilot:
    provider: github-copilot
    model: gpt-5.6-sol
    provider_opts:
      api_type: openai_responses # 或 openai_chatcompletions
```

## 自定义 HTTP 头

`provider_opts.http_headers` 是一个通用逃生舱口，适用于任何 OpenAI 兼容提供商，不仅仅是 GitHub Copilot。每个键/值对都添加到每个传出请求：

```yaml
models:
  my_model:
    provider: openai
    model: gpt-5.6-sol
    provider_opts:
      http_headers:
        X-Request-Source: docker-agent
        X-Tenant-Id: my-team
```

## 工作原理

GitHub Copilot 在 Docker Agent 中作为内置别名实现：

- **API 类型：** OpenAI 兼容；按模型自动选择 Chat Completions 或 Responses
- **基础 URL：** `https://api.githubcopilot.com`
- **令牌变量：** `GITHUB_TOKEN`，回退到 `GH_TOKEN`
- **默认头：** `Copilot-Integration-Id: copilot-developer-cli`

这意味着使用与 OpenAI 相同的客户端，因此 Docker Agent 支持的每个 OpenAI 功能（工具调用、结构化输出、多模态输入等）在底层模型支持时都可用。
