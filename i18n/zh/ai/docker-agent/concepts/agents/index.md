---
title: 代理
description: 代理是 Docker Agent 的核心构建块。每个代理都是一个由 AI 驱动的实体，具有模型、指令、工具和可选的子代理。
---

# 代理

_代理是 Docker Agent 的核心构建块。每个代理都是一个由 AI 驱动的实体，具有模型、指令、工具和可选的子代理。_

## 什么是代理？

Docker Agent 中的代理由以下部分定义：

- **模型** — 为其提供支持的 AI 模型（例如 Claude、GPT-5、Gemini）。请参阅[模型](/ai/docker-agent/concepts/models/)。
- **描述** — 代理功能的简要概述（供其他代理用于委派任务）
- **指令** — 定义代理行为和个性的系统提示
- **工具** — 诸如文件系统访问、shell 命令或外部 API 等功能
- **子代理** — 它可以委派任务的其他代理

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 专家软件开发者
    instruction: |
      您是一位专家开发者。编写简洁、高效的代码
      并逐步解释您的推理过程。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think
```

## 根代理

每个 Docker Agent 配置都有一个**根代理** — 接收用户消息的入口点。在单代理设置中，这是唯一的代理。在多代理设置中，根代理充当协调者，将任务委派给专门的子代理。

> [!NOTE]
> **命名**
>
> 默认情况下，您的 YAML 中定义的第一个代理（或名为 `root` 的代理）是根代理。您也可以使用 `docker agent run config.yaml -a agent_name` 指定从哪个代理开始。

## 代理属性

| 属性                   | 类型    | 必需 | 描述                                                           |
| ---------------------- | ------- | ---- | -------------------------------------------------------------- |
| `model`                | string  | 除非设置了 `harness`        | 模型引用（内联形式如 `openai/gpt-5` 或命名模型） |
| `description`          | string  | ✗    | 代理的功能 — 供其他代理用于委派任务                             |
| `instruction`          | string  | ✗    | 定义行为的系统提示                                              |
| `toolsets`             | array   | ✗    | 工具配置列表                                                    |
| `sub_agents`           | array   | ✗    | 此代理可以委派任务的代理名称                                     |
| `fallback`             | object  | ✗    | 用于弹性的后备模型配置                                          |
| `add_date`             | boolean | ✗    | 在上下文中包含当前日期                                          |
| `add_environment_info` | boolean | ✗    | 在上下文中包含操作系统、工作目录、git 信息                       |
| `max_iterations`       | int     | ✗    | 最大工具调用循环次数（默认：无限制）                             |
| `commands`             | object  | ✗    | 可通过 `/command` 调用的命名提示                                |
| `skills`               | boolean \| list | ✗    | 启用技能发现和加载。`true` = `["local"]`；列表值可以将 `"local"` 与远程技能服务器 URL 组合。 |

## 模型后备

代理可以在主模型不可用时自动故障转移到备用模型：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    fallback:
      models:
        - openai/gpt-5
        - google/gemini-3.5-flash
      retries: 2 # 针对 5xx 错误的每个模型重试次数
      cooldown: 1m # 在遇到 429 后坚持使用后备模型
```

## 命名命令

定义可作为命令调用的可重用提示：

```yaml
agents:
  root:
    model: openai/gpt-5
    instruction: 您是一个有用的助手。
    commands:
      df: "检查我的磁盘上有多少可用空间"
      greet: "向 ${env.USER} 打招呼"
```

```bash
# 运行命名命令
$ docker agent run agent.yaml /df
$ docker agent run agent.yaml /greet
```

命令支持使用 JavaScript 模板字面量语法进行环境变量插值。未定义的变量将扩展为空字符串。

## 默认代理

在不带配置参数的情况下运行 `docker agent run` 时，如果当前目录中存在 `docker-agent.yaml`、`docker-agent.yml` 或 `docker-agent.hcl`，则使用它们。否则，它会使用一个功能强大的内置默认代理，用于快速执行任务而无需任何配置。

```bash
# 使用项目配置或内置默认代理
$ docker agent run

# 使用别名覆盖默认值
$ docker agent alias add default /path/to/my-agent.yaml
$ docker agent run  # 现在运行您的自定义代理
```

> [!TIP]
> **另请参阅**
>
> 有关可重用的特定任务指令，请参阅[技能](/ai/docker-agent/features/skills/)。有关多代理模式，请参阅[多代理](/ai/docker-agent/concepts/multi-agent/)。有关完整配置参考，请参阅[代理配置](/ai/docker-agent/configuration/agents/)。
