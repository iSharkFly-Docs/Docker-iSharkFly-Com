---
title: 快速入门
description: 在 5 分钟内启动并运行 Docker Agent。选择最适合您的路径。
---

# 快速入门

_在 5 分钟内启动并运行 Docker Agent。选择最适合您的路径。_

## 选项 A：运行默认代理

尝试 Docker Agent 的最快方式——无需配置文件：

```bash
# 使用交互式 TUI 启动默认代理
$ docker agent run
```

这将启动一个具有合理默认设置的通用助手。直接开始对话即可。

> [!NOTE]
> 这需要一个模型：云提供商 API 密钥，或通过 Docker Model Runner 拉取的本地模型。[设置模型](/ai/docker-agent/getting-started/set-up-a-model/)介绍了这两种路径。

## 选项 B：从注册表运行代理

运行通过任何 OCI 兼容注册表共享的代理——无需本地 YAML：

```bash
$ docker agent run myorg/agent:tag
```

## 选项 C：交互式生成配置

使用 `docker agent new` 命令通过提示引导生成配置文件：

```bash
# 交互式向导
$ docker agent new

# 或直接指定选项
$ docker agent new --model openai/gpt-5

# 覆盖迭代限制
$ docker agent new --model dmr/ai/gemma3-qat:12B --max-iterations 15
```

构建器会根据代理的用途选择文件名。运行它创建的文件；例如，如果它创建了 `agent.yaml`：

```bash
$ docker agent run agent.yaml
```

## 选项 D：手动编写配置

手动创建 `agent.yaml` 以获得完全控制。这是一个最小示例：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: A helpful coding assistant
    instruction: |
      You are an expert software developer. Help users write
      clean, efficient code. Explain your reasoning.
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```

这为您的代理提供了：

- **Claude Sonnet 4.5** 作为底层模型
- **文件系统访问** 用于读写文件
- **Shell 访问** 用于运行命令
- **思考工具** 用于逐步推理

此配置需要设置 `ANTHROPIC_API_KEY`。请参阅[设置模型](/ai/docker-agent/getting-started/set-up-a-model/)了解在哪里设置，或使用不需要密钥的本地 `dmr/...` 模型。

```bash
# 启动交互式终端 UI
$ docker agent run agent.yaml
```

> [!TIP]
> **更喜欢 HCL？**
>
> 您可以使用带标签的块和 heredocs 将相同的配置写成 `agent.hcl`。请参阅 [HCL 配置](/ai/docker-agent/configuration/hcl/)。

## 试一试

代理运行后，尝试让它：

- _"列出当前目录中的文件"_
- _"创建一个获取天气数据的 Python 脚本"_
- _"解释 main.go 中的代码做了什么"_

> [!TIP]
> 添加 `--yolo` 自动批准所有工具调用：`docker agent run agent.yaml --yolo`

## 参加交互式导览

更喜欢边做边学？运行：

```bash
$ docker agent getting-started
```

这将在聊天 UI 中启动一个简短的脚本化导览：发送消息、批准工具调用、命令面板和斜杠命令。您可以随时按 <kbd>Esc</kbd> 跳过，稍后可以使用相同的命令或 `/getting-started` 斜杠命令重新开始。

## 非交互模式

使用 `docker agent run --exec` 执行一次性任务：

```bash
# 提出单个问题
$ docker agent run --exec agent.yaml "Create a Dockerfile for a Node.js app"

# 管道输入
$ cat error.log | docker agent run --exec agent.yaml "What's wrong in this log?"
```

## 添加更多功能

为您的代理添加持久记忆和网络搜索：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: Research assistant with memory
    instruction: |
      You are a research assistant. Search the web for information,
      remember important findings, and provide thorough analysis.
    toolsets:
      - type: think
      - type: memory
        path: ./research.db
      - type: mcp
        ref: docker:duckduckgo
```

> [!NOTE]
> **Docker MCP 工具**
>
> `ref: docker:duckduckgo` 语法在 Docker 容器中运行 DuckDuckGo MCP 服务器。这是使用 MCP 工具的推荐方式——安全、隔离且易于配置。需要 Docker Desktop。

## 下一步

- [**理解代理**](/ai/docker-agent/concepts/agents/) — 了解代理如何工作以及您可以配置什么。
- [**多代理系统**](/ai/docker-agent/concepts/multi-agent/) — 构建协作代理团队。
- [**配置参考**](/ai/docker-agent/configuration/overview/) — 所有 YAML 和 HCL 选项的完整参考。
- [**故障排除**](/ai/docker-agent/guides/troubleshooting/) — 遇到问题？调试技巧和常见修复方法。
