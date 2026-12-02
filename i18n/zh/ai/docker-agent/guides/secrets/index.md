---
title: 管理密钥
description: 如何使用环境变量、env 文件、Docker Compose 密钥和 1Password 引用安全地向 Docker Agent 提供 API 密钥和凭据。
---

# 管理密钥

_如何安全地向 Docker Agent 提供 API 密钥和凭据。_

## 概述

Docker Agent 需要 API 密钥来与模型提供商（OpenAI、Anthropic 等）和 MCP 工具服务器（GitHub、Slack 等）通信。避免在 Agent 配置字段（如 `env`、headers 或 URL）中放置文字密钥。Docker Agent 可以在运行时通过密钥提供商链解析它们，按顺序检查（请参阅 `pkg/environment/default.go`）：

| 优先级 | 提供商 | 描述 |
| --- | --- | --- |
| 1 | [环境变量](#环境变量) | `export OPENAI_API_KEY=sk-...` |
| 2 | [Docker Compose 密钥](#docker-compose-密钥) | `/run/secrets/` 中的文件 |
| 3 | [Docker Agent env 文件](#docker-agent-env-文件) | `~/.config/cagent/.env`，由 `docker agent setup` 写入 |
| 4 | [ChatGPT 登录](/ai/docker-agent/providers/chatgpt/) | 来自 `docker agent setup` 创建的帐户登录的 `CHATGPT_OAUTH_TOKEN` |
| 5 | [凭据助手](#凭据助手) | 在 `~/.config/cagent/config.yaml` 的 `credential_helper:` 下声明的自定义命令 |
| 6 | [Docker Desktop](#docker-desktop) | Docker Desktop 后端存储的密钥（在 Desktop 安装中无需设置） |

第一个有值的提供商获胜。您可以混合搭配——例如，对一个密钥使用环境变量，对另一个使用 Docker Agent env 文件。

> [!NOTE]
> 旧版 Docker Agent 还可以从 macOS 钥匙串和 `pass` 密码管理器读取密钥。这些来源不再被查询：将存储在那里的任何密钥迁移到上述来源之一，例如通过重新运行 `docker agent setup`。

无论哪个提供商返回值，如果该值看起来像 [1Password 密钥引用](#1password-引用)（以 `op://` 开头），Docker Agent 会在将其交给模型提供商或工具之前通过 `op` CLI 解析它。

当 Docker Agent 使用 `--sandbox` 运行 Agent 且配置了 Docker AI 网关时，沙盒代理自己对网关请求进行身份验证：它将您的 Docker 登录令牌注入到网关主机的 HTTPS 请求中（仅限 docker.com 域）。令牌永远不会进入沙盒——在其中，`DOCKER_TOKEN` 是代理管理的占位符。

## 环境变量

最简单的方法。在运行 Docker Agent 之前在 shell 中设置变量：

```bash
export OPENAI_API_KEY=sk-...
export ANTHROPIC_API_KEY=sk-ant-...
docker agent run agent.yaml
```

请参阅[提供商凭据](/ai/docker-agent/providers/overview/#provider-credentials)获取提供商特定环境变量和身份验证方法的完整列表。

MCP 工具可能需要额外的变量。例如，GitHub MCP 服务器需要 `GITHUB_PERSONAL_ACCESS_TOKEN`。这些通过配置中的 `env` 字段传递给工具：

```yaml
toolsets:
  - type: mcp
    ref: docker:github-official
    env:
      GITHUB_PERSONAL_ACCESS_TOKEN: $GITHUB_PERSONAL_ACCESS_TOKEN
```

## Env 文件

为方便起见，您可以将密钥存储在 `.env` 文件中，并通过 `--env-from-file` 传递给 Docker Agent：

```bash
# .env
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
GITHUB_PERSONAL_ACCESS_TOKEN=ghp_...
```

```bash
docker agent run agent.yaml --env-from-file .env
```

文件格式支持：

- `KEY=VALUE` 对，每行一个
- 以 `#` 开头的注释
- 带引号的值：`KEY="value with spaces"`
- 忽略空行

> [!IMPORTANT]
> 将 `.env` 添加到您的 `.gitignore` 以避免将密钥提交到版本控制。

## Docker Agent env 文件

位于 `~/.config/cagent/.env` 的 `.env` 文件（与上述格式相同）在每次运行时自动读取——不需要 `--env-from-file` 标志。当您选择 env 文件位置时，这是 [`docker agent setup`](/ai/docker-agent/features/cli/#docker-agent-setup) 存储 API 密钥的位置，您可以手动编辑它：

```bash
# ~/.config/cagent/.env
OPENAI_API_KEY=sk-...
```

该文件使用仅所有者权限（`0600`）创建，但值以纯文本存储。

## Docker Compose 密钥

使用 Docker Compose 在容器中运行 Docker Agent 时，您可以使用 [Compose 密钥](/compose/how-tos/use-secrets)安全地注入凭据。Compose 将密钥作为文件挂载到 `/run/secrets/` 下，Docker Agent 自动从此位置读取。

### 从文件

将每个密钥存储在自己的文件中，然后在 `compose.yaml` 中引用它：

```bash
echo -n "sk-ant-your-key-here" > .anthropic_api_key
```

```yaml
# compose.yaml
services:
  agent:
    image: docker/docker-agent
    command: run --exec /app/agent.yaml "Hello!"
    secrets:
      - ANTHROPIC_API_KEY
    volumes:
      - ./agent.yaml:/app/agent.yaml:ro

secrets:
  ANTHROPIC_API_KEY:
    file: ./.anthropic_api_key
```

Docker Compose 将文件挂载为 `/run/secrets/ANTHROPIC_API_KEY`。Docker Agent 无需额外配置即可获取它。

### 从主机环境变量

在 CI/CD 管道中，密钥通常作为环境变量注入。Compose 可以将这些转发到 `/run/secrets/`：

```yaml
secrets:
  ANTHROPIC_API_KEY:
    environment: "ANTHROPIC_API_KEY"
```

### 多个密钥

```yaml
services:
  agent:
    image: docker/docker-agent
    command: run --exec /app/agent.yaml "Summarize my GitHub issues"
    secrets:
      - ANTHROPIC_API_KEY
      - GITHUB_PERSONAL_ACCESS_TOKEN
    volumes:
      - ./agent.yaml:/app/agent.yaml:ro

secrets:
  ANTHROPIC_API_KEY:
    file: ./.anthropic_api_key
  GITHUB_PERSONAL_ACCESS_TOKEN:
    file: ./.github_token
```

### 为什么使用 Compose 密钥而不是环境变量？

| 方面 | 环境变量 | Compose 密钥 |
| --- | --- | --- |
| 存储 | 在内存中，通过 `docker inspect` 可见 | 作为 tmpfs 文件挂载在 `/run/secrets/` 下 |
| 可见性 | 在进程列表和 inspect 输出中显示 | 不在 `docker inspect` 中暴露 |
| 最适合 | 开发 | 生产和 CI/CD |

## 凭据助手

Docker Agent 可以执行您在用户配置中定义的外部凭据助手。当您的组织已经有想要重用的密钥守护程序（HashiCorp Vault、1Password CLI、`bitwarden-cli` 等）时，这很有用。

在 `~/.config/cagent/config.yaml` 中声明助手：

```yaml
# ~/.config/cagent/config.yaml
credential_helper:
  command: op
  args: ["read", "op://Personal/docker-agent"]
```

命令使用变量名称作为最后一个参数调用，必须将密钥值打印到 stdout。

## Docker Desktop

在安装了 Docker Desktop 的机器上，Docker Agent 向 Docker Desktop 的后端查询针对您登录的 Docker 帐户存储的密钥。这是透明的——无需额外配置——这就是已登录的 Docker 用户在不设置任何环境变量的情况下获取提供商 API 密钥的方式。

## Docker 身份验证

通过 [Docker 模型网关](/ai/docker-agent/configuration/models/)路由模型流量需要 Docker 令牌。Docker Desktop 发出的令牌有效期为 15 分钟，Docker Agent 无法续期，因此当 Desktop 没有可用的东西——它已登出、未运行或其自身刷新卡住——Docker Agent 会将 `docker login` 留在您凭据存储中的长期访问令牌交换为新的 Docker 令牌，这与 `docker login` 本身执行的交换相同。因此使用 `docker login` 登录就足够了；不需要 Docker Desktop。

仅交换 Docker 访问令牌——`docker login` 存储的 `dckr_…` 密钥——永远不是帐户密码，交换通过 HTTPS 发送到 Docker Hub。生成的 bearer 令牌缓存在 Docker Agent 缓存目录下的私有文件中，以便兄弟进程重用它而不是自己铸造，并且在 `docker logout` 或帐户切换后几秒钟内停止使用。运行 `docker agent debug auth` 查看正在使用的令牌及其来源。

设置 `DOCKER_AGENT_NO_TOKEN_EXCHANGE=1` 以选择退出：Docker Agent 然后仅依赖 Docker Desktop。

## 1Password 引用

通过上述链解析的任何密钥值都可以是 **1Password 密钥引用**而不是文字密钥。如果值以 `op://` 开头，Docker Agent 通过调用 [1Password CLI](https://developer.1password.com/docs/cli/)（`op read <reference>`）解析它并使用结果。

这适用于每个提供商——最常见的是环境变量或 env 文件：

```bash
export OPENAI_API_KEY="op://Personal/OpenAI/api-key"
docker agent run agent.yaml
```

引用遵循 `op://<vault>/<item>/<field>` 格式。确保 `op` CLI 已安装并且您已登录（`op signin`），以便非交互式读取成功。

> [!WARNING]
> **解析失败时的行为**
>
> 如果值以 `op://` 开头但 `op` CLI 未安装，或者无法读取引用（未登录、路径错误、锁定的保管库），Docker Agent 记录警告并使用**空值**——它永远不会将原始 `op://` 引用转发给模型提供商或工具。已解析的引用（和确定性失败）在运行的生命周期内缓存；瞬态失败（如取消的查找）不缓存，因此后续尝试可以重试。

## 选择方法

| 方法 | 最适合 | 设置工作量 |
| --- | --- | --- |
| 环境变量 | 快速本地开发、脚本 | 低 |
| Env 文件 | 团队项目、多个密钥 | 低 |
| Docker Agent env 文件 | 跨所有项目使用的密钥，由 `docker agent setup` 写入 | 低 |
| Docker Compose 密钥 | 容器化部署、CI/CD | 中 |
| 凭据助手 | 重用现有密钥守护程序（Vault、1Password CLI...） | 中 |
| 1Password 引用（`op://`） | 已经使用 1Password 的团队 | 低 |

您可以组合方法。例如，在 Docker Agent env 文件中存储长期提供商密钥，通过 env 文件传递项目特定的 MCP 令牌。

## 防止密钥泄露

提供商密钥存在于密钥存储中，并通过上述链传递给 Docker Agent——Agent 本身永远不会将它们作为输入接收。但**对话的内容**仍然可以泄露凭据：用户粘贴令牌、工具返回带有嵌入密钥的配置文件、记录被转储到提示中。

默认启用密钥编辑作为纵深防御。在 Agent 上设置 `redact_secrets: false` 以选择退出；下面的显式 `true` 等同于省略该字段。它从以下内容中清除检测到的密钥：

- 每个传出工具调用的参数（在工具看到它们之前），
- 每个传出聊天消息（在模型提供商看到它们之前），以及
- 每个工具的输出（在它到达事件消费者、持久化会话文件、`post_tool_use` 钩子输入或下一个 LLM 调用之前）。

```yaml
agents:
  root:
    model: openai/gpt-5
    description: A helpful assistant
    instruction: You are a helpful assistant.
    redact_secrets: true
    toolsets:
      - type: shell
```

规则集涵盖 GitHub PAT、AWS / GCP / Azure 凭据、Stripe / Slack / GitLab / Hugging Face 令牌、JWT、PEM 编码的私钥、Docker Hub PAT 等。每个检测到的范围被文字 `[REDACTED]` 替换。请参阅 Agent 配置参考中的[编辑密钥](/ai/docker-agent/configuration/agents/#redacting-secrets)部分获取完整图片和关于假阴性的重要注意事项。
