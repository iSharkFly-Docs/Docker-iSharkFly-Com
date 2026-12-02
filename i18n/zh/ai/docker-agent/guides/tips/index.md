---
title: 技巧和最佳实践
description: 构建有效、高效和安全 Agent 的专家指导。
---

# 技巧和最佳实践

_构建有效、高效和安全 Agent 的专家指导。_

## 配置技巧

### 使用 Auto 模式快速开始

没有配置文件？Docker Agent 可以自动检测您可用的 API 密钥并使用适当的模型：

```bash
# 自动使用最佳可用提供商
$ docker agent run

```

使用 `docker agent doctor` 查看 `auto` 从您可用的凭据和本地模型中选择哪个提供商。

特殊的 `auto` 模型值也适用于配置：

```yaml
agents:
  root:
    model: auto # 使用最佳可用提供商
    description: Adaptive assistant
    instruction: You are a helpful assistant.
```

### 环境变量插值

命令支持用于环境变量的 JavaScript 模板文字语法：

```yaml
agents:
  root:
    model: openai/gpt-4o
    description: Deployment assistant
    instruction: You help with deployments.
    commands:
      # 简单变量
      greet: "Hello ${env.USER}!"

      # 带默认值
      deploy: "Deploy to ${env.ENV || 'staging'}"

      # 多个变量
      release: "Release ${env.PROJECT} v${env.VERSION || '1.0.0'}"
```

### 模型别名自动固定

Docker Agent 自动将模型别名解析为其最新的固定版本。这确保了可重现的行为：

```yaml
# 您写：
model: anthropic/claude-sonnet-4-5

# docker-agent 解析为：
# anthropic/claude-sonnet-4-5-20250929（或最新可用）
```

要使用特定版本，请在配置中显式指定。

## 性能技巧

### 延迟工具以加快启动

大型 MCP 工具集可能会减慢 Agent 启动速度。使用 `defer` 按需加载工具：

```yaml
agents:
  root:
    model: openai/gpt-4o
    description: Multi-tool assistant
    instruction: You have many tools available.
    toolsets:
      - type: mcp
        ref: docker:github-official
        defer: true
      - type: mcp
        ref: docker:slack
        defer: true
      - type: mcp
        ref: docker:linear
        defer: true
```

或延迟工具集内的特定工具：

```yaml
toolsets:
  - type: mcp
    ref: docker:github-official
    defer:
      - "list_issues"
      - "search_repos"
  - type: mcp
    ref: docker:slack
    defer:
      - "list_channels"
```

### 过滤 MCP 工具

许多 MCP 服务器暴露数十个工具。过滤到您只需要的：

```yaml
toolsets:
  - type: mcp
    ref: docker:github-official
    # 仅暴露这些特定工具
    tools:
      - list_issues
      - create_issue
      - get_pull_request
      - create_pull_request
```

更少的工具意味着更快的工具选择和模型更少的困惑。

### 设置 max_iterations

始终为具有强大工具的 Agent 设置 `max_iterations` 以防止无限循环：

```yaml
agents:
  developer:
    model: anthropic/claude-sonnet-4-5
    description: Development assistant
    instruction: You are a developer.
    max_iterations: 30 # 开发任务的合理限制
    toolsets:
      - type: filesystem
      - type: shell
```

典型值：开发 Agent 20-30，简单任务 10-15。

## 可靠性技巧

### 使用回退模型

配置回退模型以应对提供商中断或速率限制：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: Reliable assistant
    instruction: You are a helpful assistant.
    fallback:
      models:
        # 不同提供商以获得弹性
        - openai/gpt-4o
        # 更便宜的模型作为最后手段
        - openai/gpt-4o-mini
      retries: 2 # 对 5xx 错误重试两次
      cooldown: 1m # 在速率限制后坚持使用回退 1 分钟
```

**回退链的最佳实践：**

- 使用不同的提供商以获得真正的冗余
- 按偏好排序（最佳优先）
- 包括更便宜/更快的模型作为最后手段

### 对非推理模型使用 Think 工具

`think` 工具为缺乏内置思考能力的模型提供推理草稿本：

```yaml
toolsets:
  - type: think # 对没有原生推理的模型有用
```

Agent 将其用作规划和决策的草稿本。如果您的模型已经支持[思考预算](/ai/docker-agent/configuration/models/#thinking-budget)（例如，具有扩展思考的 Claude、OpenAI o 系列、启用思考的 Gemini），则不需要此工具——模型可以在内部推理。

## 安全技巧

### 谨慎使用 --yolo 模式

`--yolo` 标志无需确认即可自动批准所有工具调用：

```bash
# 自动批准所有（谨慎使用！）
$ docker agent run agent.yaml --yolo
```

**何时适用：**

- 具有受控输入的 CI/CD 管道
- 自动化测试
- 仅具有安全、只读工具的 Agent

**何时避免：**

- 具有未经测试提示的交互式会话
- 具有 shell 或文件系统写入访问权限的 Agent
- 未经审查的操作可能造成伤害的任何情况

### 将权限与沙盒结合使用

为了纵深防御，同时使用权限和[沙盒模式](/ai/docker-agent/configuration/sandbox/)：

```yaml
agents:
  secure_dev:
    model: anthropic/claude-sonnet-4-5
    description: Secure development assistant
    instruction: You are a secure coding assistant.
    toolsets:
      - type: filesystem
      - type: shell

permissions:
  allow:
    - "read_*"
    - "shell:cmd=go*"
    - "shell:cmd=npm*"
  deny:
    - "shell:cmd=sudo*"
    - "shell:cmd=rm*-rf*"
```

```bash
# 启用沙盒运行
docker-agent run --sandbox agent.yaml
```

### 设置全局权限护栏

在用户配置中使用[全局权限](/ai/docker-agent/configuration/permissions/#global-permissions)以在每个 Agent 上强制执行安全规则：

```yaml
# ~/.config/cagent/config.yaml
settings:
  permissions:
    deny:
      - "shell:cmd=sudo*"
      - "shell:cmd=rm*-rf*"
      - "shell:cmd=git push --force*"
    allow:
      - "read_*"
      - "shell:cmd=ls*"
      - "shell:cmd=cat*"
```

这些规则与任何 Agent 级权限合并。来自全局配置的拒绝模式不能被 Agent 配置覆盖，因此您可以信任危险命令无论运行哪个 Agent 都保持被阻止。

### 使用钩子进行审计日志记录

记录所有工具调用以进行合规性或调试：

```yaml
agents:
  audited:
    model: openai/gpt-4o
    description: Audited assistant
    instruction: You are a helpful assistant.
    hooks:
      post_tool_use:
        - matcher: "*"
          hooks:
            - type: command
              command: "./scripts/audit-log.sh"
```

## 多 Agent 技巧

### 交接 vs 子 Agent

了解 `sub_agents` 和 `handoffs` 之间的区别：

- **`sub_agents`（transfer_task）** — 将任务委托给子会话中的子项，等待结果，然后继续。层级式：父项保持控制。

  ```yaml
  sub_agents: [researcher, writer]
  ```

- **`handoffs`（点对点）** — 将整个对话交给同一会话中的另一个 Agent。活动 Agent 切换并看到完整历史。Agent 可以形成循环。

  ```yaml
  handoffs:
    - specialist
    - summarizer
  ```

请参阅[多 Agent 系统](/ai/docker-agent/concepts/multi-agent/)获取详细比较。

### 给子 Agent 清晰的描述

根 Agent 使用描述来决定委托给哪个子 Agent：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: Technical lead
    instruction: Delegate to specialists based on the task.
    sub_agents: [frontend, backend, devops]

  frontend:
    model: openai/gpt-4o
    # 好：具体且可操作
    description: |
      Frontend specialist. Handles React, TypeScript, CSS, 
      UI components, and browser-related issues.

  backend:
    model: openai/gpt-4o
    # 好：清晰的领域边界
    description: |
      Backend specialist. Handles APIs, databases, 
      server logic, and Go/Python code.

  devops:
    model: openai/gpt-4o
    description: |
      DevOps specialist. Handles CI/CD, Docker, Kubernetes,
      infrastructure, and deployment pipelines.
```

## 调试技巧

### 启用调试日志记录

使用 `--debug` 标志查看详细的执行日志：

```bash
# 默认日志位置：~/.cagent/cagent.debug.log
$ docker agent run agent.yaml --debug

# 自定义日志位置
$ docker agent run agent.yaml --debug --log-file ./debug.log
```

### 检查 Token 使用情况

在会话期间使用 `/cost` 命令查看 token 消耗：

```text
/cost

Token Usage:
  Input:  12,456 tokens
  Output:  3,789 tokens
  Total:  16,245 tokens
```

### 压缩长会话

如果会话变得太长，使用 `/compact` 来摘要和减少上下文：

```text
/compact

Session compacted. Summary generated and history trimmed.
```

## 更多技巧

### 用户定义的默认模型

在 `~/.config/cagent/config.yaml` 中设置您首选的默认模型：

```yaml
settings:
  default_model: anthropic/claude-sonnet-4-5
```

当您在没有配置参数的情况下运行 `docker agent run` 且不存在项目级 `docker-agent.yaml`、`docker-agent.yml` 或 `docker-agent.hcl` 时，内置默认 Agent 使用此模型。

### 使用钩子获取桌面通知

长时间运行的 Agent 不应该需要盯着终端。向用户配置添加[全局钩子](/ai/docker-agent/configuration/hooks/#global-user-level-hooks)，以便每个 Agent 在需要注意或完成时通知您：

```yaml
# ~/.config/cagent/config.yaml
settings:
  hooks:
    # Agent 正在等待您的输入（问题、批准提示...）
    on_user_input:
      - type: command
        command: osascript -e 'display notification "Agent needs your input" with title "docker-agent"'

    # Agent 完成响应
    stop:
      - type: command
        command: osascript -e 'display notification "Task finished" with title "docker-agent"'
```

在 Linux 上，将 `osascript` 替换为 `notify-send`：

```yaml
command: notify-send "docker-agent" "Agent needs your input"
```

钩子继承 Docker Agent 的环境，因此这在桌面终端中按原样工作。在分离的上下文（SSH、在桌面会话之外启动的 tmux、容器）中，`notify-send` 需要会话的 `DISPLAY` 和 `DBUS_SESSION_BUS_ADDRESS` 才能到达通知守护程序，没有它们会静默失败。使用每钩子 `env` 选项传递它们：

```yaml
on_user_input:
  - type: command
    command: notify-send "docker-agent" "Agent needs your input"
    env:
      DISPLAY: ":0"
      DBUS_SESSION_BUS_ADDRESS: "unix:path=/run/user/1000/bus"
```

要在错误和警告时也收到警报，钩子 `notification` 事件并从 stdin 上的 JSON 有效负载读取消息：

```yaml
settings:
  hooks:
    notification:
      - type: command
        timeout: 10
        command: |
          MESSAGE=$(cat | jq -r '.notification_message // "Agent error"')
          osascript -e "display notification \"$MESSAGE\" with title \"docker-agent\""
```

如果声音足够，改为设置 `settings: { sound: true }`——当任务出错时 Docker Agent 播放失败声音，当运行超过 `sound_threshold` 秒（默认 10）的任务完成时播放成功声音。

请参阅[钩子文档](/ai/docker-agent/configuration/hooks/)获取完整的事件列表、它们的有效负载和每钩子选项（`env`、`working_dir`、`timeout`）。

### 使用钩子注入当前会话 ID

在 `session_start` 上使用 `add_context` [内置钩子](/ai/docker-agent/configuration/hooks/#template-context-with-add_context)使当前会话 ID 对模型可用。它针对钩子输入渲染 Go 模板并将结果添加到模型的上下文中，无需 shell、`jq` 或其他外部依赖项：

```yaml
agents:
  root:
    model: openai/gpt-4o
    description: Session-aware assistant
    instruction: You are a helpful assistant.
    hooks:
      session_start:
        - type: builtin
          command: add_context
          args:
            - "Current session ID: {{ .SessionID }}"
```

模板使用 Go 字段名称如 `.SessionID`、`.AgentName` 和 `.Cwd`，而不是命令钩子使用的 JSON 名称。

模型接收诸如 `Current session ID: 550e8400-e29b-41d4-a716-446655440000` 的上下文；这不是可见的聊天消息。使用 `turn_start` 而不是 `session_start` 在每次模型调用前刷新上下文。

### GitHub PR 审查器示例

将 Docker Agent 用作 GitHub Actions PR 审查器：

```yaml
# .github/workflows/pr-review.yml
name: PR Review
on:
  pull_request:
    types: [opened, synchronize]

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run docker-agent review
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
          GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: |
          # 安装 docker-agent
          curl -fL "https://github.com/docker/docker-agent/releases/latest/download/docker-agent-linux-amd64" -o docker-agent
          chmod +x docker-agent
          mkdir -p ~/.docker/cli-plugins
          mv docker-agent ~/.docker/cli-plugins/

          # 运行审查
          docker agent run --exec reviewer.yaml --yolo \
            "Review PR #${{ github.event.pull_request.number }}"
```

带有简单的审查器 Agent：

```yaml
# reviewer.yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: PR reviewer
    instruction: |
      Review pull requests for code quality, bugs, and security issues.
      Be constructive and specific in your feedback.
    toolsets:
      - type: mcp
        ref: docker:github-official
      - type: think
```
