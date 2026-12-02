---
title: 设置模型
description: "让 Docker Agent 可以使用模型：连接云提供商、使用 Docker Model Runner 运行本地模型，或注册自定义的 OpenAI 兼容端点。"
---

# 设置模型

_大多数代理需要一个模型来进行思考：连接内置的云提供商、使用 Docker Model Runner 在本地运行模型，或注册自定义的 OpenAI 兼容端点。本页详细介绍每种路径——以及一个例外：委托给使用 Claude 订阅的 Claude Code CLI 的代理，这种情况完全不需要模型。_

## 选择路径

|               | 内置云提供商（路径 A）                      | 本地模型（路径 B）                        |
| ------------- | ------------------------------------------ | ---------------------------------------- |
| 您需要        | 一个账户和凭据（通常是 API 密钥）            | 启用了 Model Runner 的 Docker Desktop     |
| 费用          | 按令牌付费                                  | 下载模型后免费                            |
| 您的数据      | 发送给提供商                                | 永远不会离开您的机器                       |
| 模型质量      | 前沿模型（Claude、GPT-5、Gemini）           | 适合您硬件的开放模型                       |

您可以同时设置两者。当您不指定模型时，Docker Agent 的 `auto` 选择会选取第一个配置了凭据的云提供商，如果没有则回退到本地拉取的 Docker Model Runner 模型。

另外两条路径涵盖了其余情况：如果您的模型位于自己的 OpenAI 兼容端点后面（vLLM、LiteLLM、企业网关），则将其作为[自定义端点](#路径-c自定义-openai-兼容端点)（路径 C）注册其基础 URL；如果您有 **Claude 订阅**，[Claude Code 工具](#路径-dclaude-code-工具claude-订阅)（路径 D）可以运行官方的 `claude` CLI 作为代理，无需 API 密钥，也无需本地模型。

> [!TIP]
> **更喜欢向导？**
>
> `docker agent setup` 以交互方式引导完成相同的选择：选择内置提供商并存储其凭据、检查 Docker Model Runner 并拉取本地模型、注册自定义 OpenAI 兼容端点，或设置 Claude Code 工具。本页是手动版本。请参阅 [CLI 参考](/ai/docker-agent/features/cli/#docker-agent-setup)。

## 路径 A：内置云提供商

Docker Agent 内置支持许多云提供商：Anthropic、OpenAI、Google Gemini、Groq、Hugging Face、AWS Bedrock、GitHub Copilot 等。您通过名称选择这些提供商，而不是注册自定义提供商。`docker agent setup` 列出的提供商——包括 Groq 和 Hugging Face——都带有预定义的端点，因此只需设置提供商的凭据即可；一些其他内置别名需要手动配置，例如 Azure OpenAI 需要将您的资源端点作为 `base_url`。凭据通常是 API 密钥，但并非总是如此：Hugging Face 使用 `HF_TOKEN` 令牌，GitHub Copilot 使用 `GITHUB_TOKEN`，AWS Bedrock 使用您的 AWS 凭据，而 `chatgpt` 通过 `docker agent setup` 在浏览器中使用您的 ChatGPT 账户登录，无需粘贴密钥。以下步骤展示了大多数提供商遵循的 API 密钥流程。

### 1. 获取 API 密钥

在提供商的控制台中创建密钥：

| 提供商         | 环境变量              | 获取密钥地址                                                        |
| ------------- | -------------------- | ------------------------------------------------------------------- |
| Anthropic     | `ANTHROPIC_API_KEY`  | [console.anthropic.com](https://console.anthropic.com/settings/keys) |
| OpenAI        | `OPENAI_API_KEY`     | [platform.openai.com](https://platform.openai.com/api-keys)          |
| Google Gemini | `GOOGLE_API_KEY`     | [aistudio.google.com](https://aistudio.google.com/apikey)            |

每个具有 API 密钥的其他提供商工作方式相同。请参阅[模型提供商](/ai/docker-agent/providers/overview/)获取完整列表、每个提供商的凭据变量以及上面提到的例外情况。

### 2. 存储密钥

最快的方式是在 shell 中设置环境变量：

```bash
$ export ANTHROPIC_API_KEY=sk-ant-...
```

这仅在当前 shell 会话中有效。要设置一次密钥，请使用任何其他内置密钥来源：

```bash
# 环境文件，在运行时传递
$ echo 'ANTHROPIC_API_KEY=sk-ant-...' > .env
$ docker agent run --env-from-file .env

# Docker Agent 环境文件，每次运行时自动读取
# （`docker agent setup` 会为您创建并设置仅所有者可读的权限）
$ echo 'ANTHROPIC_API_KEY=sk-ant-...' >> ~/.config/cagent/.env
$ chmod 600 ~/.config/cagent/.env
```

条目名称必须与提供商期望的环境变量匹配。[管理密钥](/ai/docker-agent/guides/secrets/)涵盖了所有来源（Docker Compose 密钥、凭据助手、1Password 引用）及其检查顺序。

> [!IMPORTANT]
> 密钥永远不要放在 `agent.yaml` 中。如果使用环境文件，请将其添加到 `.gitignore`。

### 3. 验证

`docker agent doctor` 显示密钥是否可见以及来源：

```bash
$ docker agent doctor
```

```text
User configuration
  ~/.config/cagent/config.yaml: ok

Model provider credentials
  PROVIDER    STATUS    CREDENTIAL          SOURCE
  anthropic   found     ANTHROPIC_API_KEY   environment
  openai      not set   OPENAI_API_KEY      -
  ...

Docker Model Runner
  Status: not installed (https://docs.docker.com/ai/model-runner/get-started/)

Model auto-selection
  auto -> anthropic/claude-sonnet-5

No issues found.
```

### 4. 运行

```bash
$ docker agent run
```

没有配置文件时，默认代理会选择您配置的提供商。要明确指定模型，请使用 `--model` 或配置中的 `model` 字段：

```bash
$ docker agent run --model anthropic/claude-sonnet-4-5
```

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: A helpful coding assistant
    instruction: You are an expert software developer.
```

## 路径 B：本地模型（Docker Model Runner）

Docker Model Runner (DMR) 在您自己的机器上运行开放模型：无需 API 密钥、无需按令牌付费，提示永远不会离开您的计算机。

### 1. 安装 Docker Model Runner

Model Runner 随 [Docker Desktop](https://www.docker.com/products/docker-desktop/) 一起提供（在**设置 > AI** 中启用），也可用于 Docker Engine。检查它是否响应：

```bash
$ docker model status
```

如果命令缺失或失败，请按照 [Model Runner 入门指南](/ai/model-runner/get-started)操作。

### 2. 拉取模型

```bash
$ docker model pull ai/qwen3
```

`ai/qwen3` 是 Docker Agent 默认使用的模型，但来自 [Docker Hub `ai` 目录](https://hub.docker.com/u/ai)的任何模型都可以使用。选择一个适合您机器内存的模型。列出本地已有的模型：

```bash
$ docker model ls
```

### 3. 验证

```bash
$ docker agent doctor
```

```text
User configuration
  ~/.config/cagent/config.yaml: ok

Model provider credentials
  PROVIDER    STATUS    CREDENTIAL          SOURCE
  anthropic   not set   ANTHROPIC_API_KEY   -
  ...

Docker Model Runner
  Status: reachable, 1 model(s) pulled:
    - ai/qwen3:latest

Model auto-selection
  auto -> dmr/ai/qwen3:latest

No issues found.
```

### 4. 运行

```bash
$ docker agent run --model dmr/ai/qwen3
```

或在配置中：

```yaml
agents:
  root:
    model: dmr/ai/qwen3
    description: A local assistant
    instruction: You are a helpful assistant.
```

当没有配置云密钥时，直接运行 `docker agent run` 会自动选择已拉取的本地模型，因此在 `docker model pull` 之后您可以不带任何参数运行。[Docker Model Runner 提供商页面](/ai/docker-agent/providers/dmr/)涵盖了上下文大小、运行时参数和其他调优选项。

## 路径 C：自定义 OpenAI 兼容端点

如果您的模型从自己的端点提供服务（vLLM、LiteLLM、企业网关、API 代理），请将其注册为自定义提供商：您提供其基础 URL、API 格式以及持有其 API 密钥的环境变量（如果需要的话）。内置提供商如 Groq 或 Hugging Face 不需要这样做；使用[路径 A](#路径-a内置云提供商)并设置其凭据即可。

交互式向导是最快的方式：

```bash
$ docker agent setup   # 选择 "Custom OpenAI-compatible endpoint"
```

或者在用户配置（`~/.config/cagent/config.yaml`）中定义一次提供商：

```yaml
providers:
  myprovider:
    base_url: https://llm.corp.example.com/v1
    api_type: openai_chatcompletions
    token_key: MYPROVIDER_API_KEY
```

然后其模型可与所有命令一起使用：

```bash
$ docker agent models --provider myprovider
$ docker agent run --model myprovider/<model>
```

请参阅[提供商定义](/ai/docker-agent/providers/custom/#global-providers-user-configuration)获取完整参考，包括每代理文件的提供商和网关行为。

## 路径 D：Claude Code 工具（Claude 订阅）

如果您已经订阅了 Claude，代理可以将其工作委托给官方的 Claude Code CLI，而不是调用模型 API。这是一个**外部 CLI，而非提供商 API 访问**：Docker Agent 启动 `claude`，它使用自己的订阅登录进行身份验证——无需 `ANTHROPIC_API_KEY`、无需 Docker Model Runner，也没有任何令牌通过 Docker Agent 传递。

### 1. 安装并登录

安装 [Claude Code](https://docs.anthropic.com/en/docs/claude-code)，然后**以运行 `docker agent` 的相同操作系统用户和环境**登录：

```bash
$ claude auth login --claudeai   # 交互式，会打开浏览器
$ claude auth status --text      # 验证
```

### 2. 创建工具代理

`docker agent setup`（选择 "Claude Code harness"）会为您生成此文件，或者您可以自己编写：

```yaml
# claude-code-agent.yaml
agents:
  root:
    description: Claude Code running on your Claude subscription
    harness:
      type: claude-code
      effort: medium # low | medium | high | xhigh | max；省略则使用 Claude Code 默认值
```

### 3. 验证并运行

```bash
$ docker agent doctor claude-code-agent.yaml   # 检查 CLI 是否已安装并登录
$ docker agent run claude-code-agent.yaml
```

工具会以非交互方式运行 CLI 并绕过 Claude Code 的权限提示，因此请在您信任的仓库中使用——请参阅[编码工具](/ai/docker-agent/features/harnesses/)中的安全说明和完整字段参考。

## 随时检查您的设置

`docker agent doctor` 报告哪些提供商有凭据（以及来源）、Docker Model Runner 是否可访问以及拉取了哪些模型，以及 `auto` 会选择哪个模型。密钥值永远不会被打印。

```bash
$ docker agent doctor                     # 凭据、DMR 和自动选择状态
$ docker agent doctor ./agent.yaml        # 还检查该文件的要求
```

当有问题会阻止运行时，它会以非零状态退出，这使其可用作 CI 预检。请参阅 [CLI 参考](/ai/docker-agent/features/cli/#docker-agent-doctor)。

## 下一步

- [**快速入门**](/ai/docker-agent/getting-started/quickstart/) — 现在模型已可用，运行您的第一个代理。
- [**模型**](/ai/docker-agent/concepts/models/) — 内联 vs. 命名模型、回退和 `auto` 选择。
- [**管理密钥**](/ai/docker-agent/guides/secrets/) — 存储凭据的所有方式比较。
- [**故障排除**](/ai/docker-agent/guides/troubleshooting/#missing-credentials-or-model-errors) — 解析"没有可用模型"和凭据错误。
