---
title: ChatGPT（OpenAI 账户）
description: 通过 OpenAI 账户登录，使用您的 ChatGPT Plus/Pro/Business 订阅与 Docker Agent，无需 API 密钥。
---

# ChatGPT（OpenAI 账户）

_通过 OpenAI 账户登录，使用您的 ChatGPT 订阅与 Docker Agent。无需 API 密钥。_

## 概述

`chatgpt` 提供商使用 ChatGPT 账户进行身份验证（与 OpenAI 的 Codex CLI 使用的"使用 ChatGPT 登录"流程相同），而不是 `OPENAI_API_KEY`。使用量计入您的 ChatGPT Plus、Pro 或 Business 计划，而不是按令牌付费的 API 信用。

在底层，Docker Agent 与 ChatGPT Codex 后端（`https://chatgpt.com/backend-api/codex`）通信，该后端通过 OpenAI Responses API 提供 `gpt-5` 模型系列。GPT-5.6（Sol/Terra/Luna）也在那里提供；GPT-5.2 和 GPT-5.3-Codex 已弃用 ChatGPT 登录。

## 先决条件

- 付费 **ChatGPT** 订阅（Plus、Pro 或 Business）。
- 运行登录的机器上的浏览器（OAuth 流程使用固定的 `localhost:1455` 回调）。

## 登录

```bash
docker agent setup
```

在提供商列表中选择 **chatgpt**：向导不会要求 API 密钥，而是在浏览器中打开 ChatGPT 登录页面，并将生成的 OAuth 凭据存储在 Docker Agent 配置目录中（`~/.config/cagent/chatgpt-auth.json`，仅所有者权限）。访问令牌会自动刷新；只有在刷新令牌被撤销时才需要重新登录。

相关命令：

```bash
docker agent doctor                        # chatgpt 行显示凭据状态
rm ~/.config/cagent/chatgpt-auth.json      # 注销（删除存储的登录）
```

## 配置

### 内联

```yaml
agents:
  root:
    model: chatgpt/gpt-5.6
    instruction: 你是一个有帮助的助手。
```

### 命名模型

```yaml
models:
  gpt:
    provider: chatgpt
    model: gpt-5.6
    thinking_budget: medium

agents:
  root:
    model: gpt
```

## 可用模型

Codex 后端提供您 ChatGPT 计划可用的模型，通常：

| 模型                | 最适合                              |
| -------------------- | -------------------------------------- |
| `gpt-5.6`            | `gpt-5.6-sol` 的别名；通用，强推理 |
| `gpt-5.6-sol`        | 前沿模型，最强大          |
| `gpt-5.6-terra`      | 日常工作马                    |
| `gpt-5.6-luna`       | 高容量，经济高效           |
| `gpt-5.2`            | 已弃用 ChatGPT 登录        |
| `gpt-5.2-codex`      | 已弃用 ChatGPT 登录        |

努力选择器在 GPT-5.6 系列上公开 Low/Medium/High/XHigh/Max（无 Minimal）。

## 工作原理

- **身份验证：** `docker agent setup` 登录运行针对 `auth.openai.com` 的 OAuth 2.0 授权码 + PKCE 流程。存储的登录作为虚拟 `CHATGPT_OAUTH_TOKEN` 变量公开给凭据检查（doctor、`first_available`、自动模型选择）。
- **API：** 请求仅发送到 Responses API；后端没有 Chat Completions 端点，因此 `api_type` 自动固定。
- **请求形状：** 后端需要无状态请求（`store: false`）和顶级 `instructions` 字段，因此 Docker Agent 将系统消息移到那里。后端不支持客户端采样参数（`temperature`、`top_p`、`max_tokens`），它们会被丢弃。

## 图像输入

对于支持图像的模型（如 `gpt-6.1-sol`），您可以附加图像：

```bash
docker agent run examples/chatgpt-images.yaml --exec \
  --attach examples/chatgpt-images.png "描述形状和颜色。"
```

示例包含蓝色背景上居中的红色正方形。运行它需要 ChatGPT 登录和访问所选模型的权限。`gpt-6.1-sol` 的图像输入从匹配的 OpenAI 目录条目推断；不需要 `capabilities` 覆盖。

当 models.dev 没有直接的 `chatgpt/<model>` 条目时，Docker Agent 仅对**图像输入**使用匹配的 `openai/<model>` 条目。这适用于 `--attach` 图像和 MCP 工具返回的图像内容（例如截图）。工具图像在工具调用文本函数输出旁边的后续用户消息中发送。PDF、音频和视频支持、价格、上下文限制、工具支持、输出能力和 `max_tokens` 不继承。直接的 ChatGPT 目录条目优先；未知模型保持仅文本。

要有意覆盖目录能力或声明未知模型的支持，请参阅[附件能力覆盖](/ai/docker-agent/configuration/models/#attachment-capability-overrides)。图像输入支持不启用图像生成或编辑。

## 显式设置令牌

`CHATGPT_OAUTH_TOKEN` 也可以像任何其他凭据一样设置（shell 环境、`--env-from-file` 等）。显式设置的值优先于存储的登录。这对于使用预铸造访问令牌的短期 CI 运行很有用，但请注意此类令牌会过期且不会刷新。

## ChatGPT 订阅 vs. OpenAI API 密钥

| | `chatgpt` | `openai` |
| --- | --- | --- |
| 凭据 | ChatGPT 账户登录 | `OPENAI_API_KEY` |
| 计费 | 包含在 ChatGPT 计划中（有速率限制）| 按令牌付费 |
| 模型 | Codex 后端提供的 `gpt-5` 系列 | 完整的 OpenAI API 目录 |
| 采样控制（`temperature` 等）| 不支持 | 支持 |
| 嵌入/重排序 | 不支持 | 支持 |

当两个凭据都配置时，自动模型选择优先选择 `openai`；固定 `--model chatgpt/gpt-5.6`（或使用命名模型）以使用订阅。

> [!NOTE]
> Codex 后端的使用受 OpenAI 的 ChatGPT 和 Codex 条款约束。登录是按用户的；不要共享存储的凭据。
