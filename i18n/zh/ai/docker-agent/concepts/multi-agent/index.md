---
title: 多代理系统
description: 构建相互协作和委派任务的专业代理团队。
---

# 多代理系统

_构建相互协作和委派任务的专业代理团队。_

## 为什么使用多代理？

复杂的任务受益于专业化。与其让一个单体代理尝试做所有事情，您可以创建一个专注的代理**团队**：

- 一个理解总体目标并进行委派的**协调者**
- 一个具有文件系统和 shell 访问权限的**开发者**，用于编写代码
- 一个检查代码质量的**审查者**
- 一个在网上搜索信息的**研究者**

每个代理都有自己的模型、工具和指令 — 针对其特定角色进行优化。

## 两种模式：委派 vs. 交接

Docker Agent 支持两种多代理模式：

| | **委派** (`sub_agents`) | **交接** (`handoffs`) |
|---|---|---|
| **拓扑结构** | 分层（父 → 子 → 父） | 点对点图（A → B → C → A） |
| **会话** | 子代理在**子会话**中运行 | 对话保持在**同一会话**中 |
| **上下文** | 子代理获得一个清晰的任务描述 | 下一个代理看到**完整的对话历史** |
| **控制流** | 父代理阻塞直到子代理完成，然后继续 | 活动代理切换 — 之前的代理不再在循环中 |
| **工具** | `transfer_task` | `handoff` |
| **最适合** | 向专家委派任务 | 管道工作流、对话路由 |

您可以在同一配置中结合两种模式 — 一个代理可以同时拥有 `sub_agents` 和 `handoffs`。

> [!TIP]
> **何时使用哪种**
>
> **`sub_agents`** — 当协调者需要向专家发送任务并综合他们的结果时使用。
>
> **`handoffs`** — 当代理应该轮流处理同一对话（管道、路由）时使用。
>
> **`background_agents`** — 当多个独立任务可以同时运行时使用。

## 使用 `sub_agents` 进行委派

代理使用内置的 `transfer_task` 工具委派任务，该工具对任何具有 `sub_agents` 的代理自动可用。父代理向子代理发送任务，等待结果，然后继续。

1. **用户**向根代理发送消息
2. **根代理**分析请求并决定哪个子代理应该处理它
3. **根代理**使用目标代理、任务描述和预期输出调用 `transfer_task`
4. **子代理**使用其工具在自己的代理循环中处理任务
5. **结果**流回根代理，根代理向用户响应

```bash
# transfer_task 工具调用如下所示：
transfer_task(
  agent="developer",
  task="为用户身份验证创建 REST API 端点",
  expected_output="带有测试的可工作的 Go 代码"
)
```

> [!NOTE]
> **自动批准**
>
> 与其他工具不同，`transfer_task` 始终自动批准 — 无需用户确认。这允许代理之间的无缝委派。

## 交接路由

交接是一种点对点路由模式，其中代理**将整个对话交接**给另一个代理。与委派不同，没有子会话 — 对话保持在单个会话中，只是活动代理简单切换。

此模式非常适合：

- **管道工作流** — 数据流经一系列专业代理
- **对话路由** — 协调者将用户路由到正确的专家，专家在完成后可以路由回去
- **图拓扑** — 代理可以形成循环（A → B → C → A），实现迭代工作流

### 工作原理

1. **用户**向起始代理发送消息
2. **代理 A** 处理消息，然后调用 `handoff` 路由到**代理 B**
3. **代理 B** 成为活动代理并看到**完整的对话历史**
4. **代理 B** 可以响应、使用自己的工具或交接给另一个代理
5. 这会持续到代理直接响应而不交接为止

```bash
# handoff 工具调用如下所示：
handoff(
  agent="summarizer"
)
```

> [!NOTE]
> **限定的交接目标**
>
> 每个代理只能交接到其自己的 `handoffs` 数组中列出的代理。`handoff` 工具会自动注入 — 您不需要手动添加它。

### 示例

协调者路由到研究者，研究者交接给摘要者，摘要者返回到协调者：

```text
Root ──→ Researcher ──→ Summarizer ──→ Root
```

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 路由查询的协调者
    instruction: |
      将研究查询路由到研究者。
    handoffs:
      - researcher

  researcher:
    model: openai/gpt-5
    description: 网络研究者
    instruction: |
      搜索网络，然后交接给摘要者。
    toolsets:
      - type: mcp
        ref: docker:duckduckgo
    handoffs:
      - summarizer

  summarizer:
    model: openai/gpt-5
    description: 总结发现
    instruction: |
      总结研究结果，然后交接回根代理。
    handoffs:
      - root
```

> [!TIP]
> **完整管道示例**
>
> 有关具有分支和多个处理阶段的更复杂的交接图，请参阅 [`examples/handoff.yaml`](https://github.com/docker/docker-agent/blob/main/examples/handoff.yaml)。

### 强制交接

使用 `handoffs` 时，**模型决定**是否调用 `handoff` 工具 — 这意味着它可能会忘记，从而破坏依赖于严格顺序的管道。`force_handoff` 消除了这种不确定性：每当代理产生最终响应时，**运行时本身**将对话路由到指定的代理，完全绕过 LLM 的工具调用。完整的对话上下文会继续传递。

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 从输入中提取关键事实
    instruction: |
      从用户输入中提取关键事实作为项目符号列表。
    force_handoff: summarizer

  summarizer:
    model: anthropic/claude-sonnet-4-5
    description: 生成最终摘要
    instruction: |
      为用户总结提取的事实。
```

在配置加载时强制执行的规则：

- 目标必须是配置中定义的代理（或外部引用）
- 代理不能 `force_handoff` 到自身
- `force_handoff` 边的链不得形成循环（拒绝 A → B → A）

有关可运行的示例，请参阅 [`examples/force_handoff.yaml`](https://github.com/docker/docker-agent/blob/main/examples/force_handoff.yaml)。

### 钩子驱动的路由

当下一个代理取决于请求或前一个代理的答案时，`before_agent_run` 和 `after_agent_complete` [钩子](/ai/docker-agent/configuration/hooks/#agent-routing-hooks)可以选择它 — 使用命令或选择[评估器](/ai/docker-agent/configuration/evaluators/) — 而不是协调者的 LLM 调用。运行时会根据代理的 `routing.allowed_agents` 验证每个选择，在同一对话中切换代理（早期转录本保持可见），并在每个新用户请求时再次从入口代理开始。将其与 `force_handoff` 结合用于固定的延续，例如 `researcher -> reviewer`。请参阅 [`examples/hook_routing.yaml`](https://github.com/docker/docker-agent/blob/main/examples/hook_routing.yaml)。

## 使用后台代理进行并行委派

`transfer_task` 是**顺序的** — 协调者等待子代理完成后才继续。当您需要同时将工作分散到多个代理时，请使用 `background_agents` 工具集。

将其添加到您的协调者的工具集中：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 研究协调者
    sub_agents: [researcher, analyst, writer]
    toolsets:
      - type: think
      - type: background_agents
```

然后协调者可以：

1. **调度**同时调度多个任务，使用 `run_background_agent` — 每个立即返回一个任务 ID
2. **监控**使用 `list_background_agents` 或 `view_background_agent` 监控进度
3. **加入**使用 `wait_background_agents` 加入任务并收集结果 — 在继续之前检查每个任务的状态
4. **取消**使用 `stop_background_agent` 取消不再需要的任务

```bash
# 并行启动两个任务
run_background_agent(agent="researcher", task="查找有关 LLM 代理的最新论文")
run_background_agent(agent="analyst", task="分析我们当前的架构")

# 检查所有任务
list_background_agents()

# 使用调度时返回的 ID 加入两个任务
wait_background_agents(task_ids=["agent_task_abc123", "agent_task_def456"])

# 如果其加入输出被截断，则读取单个结果
view_background_agent(task_id="agent_task_abc123")
```

## 来自注册表的外部子代理

子代理不必在本地定义 — 您可以直接在 `sub_agents` 列表中引用任何 OCI 兼容注册表中的代理。这使您可以使用共享代理组建团队，而无需复制其配置。

```yaml
agents:
  root:
    model: openai/gpt-5
    description: 委派给本地和外部子代理的协调者
    instruction: |
      将任务委派给最合适的子代理。
    sub_agents:
      - local_helper
      - myorg/agent:tag # 自动从注册表拉取

  local_helper:
    model: openai/gpt-5
    description: 用于简单任务的本地助手代理
    instruction: 您是一个有用的助手。
```

外部子代理会根据其最后一个路径段自动命名（不包括标签）— 例如，`myorg/agent:tag` 变为 `agent`。您还可以使用 `name:reference` 语法为它们提供显式名称：

```yaml
    sub_agents:
      - my_agent:myorg/agent:tag  # 可用作 "my_agent"
      - reviewer:docker.io/myorg/review-agent:latest
```

### 将外部子代理固定到摘要

外部引用默认使用标签：`myorg/agent` 是 `myorg/agent:latest` 的简写形式。标签引用在**每次** `docker agent run` 时都会针对注册表重新解析：即使在会话中从未调用该子代理，每个未固定的外部子代理在启动时也会触发摘要查找。在健康的连接上，这通常每个引用增加一两秒钟（取决于您的网络和注册表），如果注册表或凭据助手行为不当，这是可能停滞的路径之一。

将引用固定到不可变摘要（`@sha256:…`）使运行时直接从本地缓存提供它，无需网络往返，因此启动保持快速，您的团队完全可重现：

```yaml
    sub_agents:
      - reviewer:docker.io/myorg/review-agent@sha256:44117e73263afa5c861bdf3730dae7925918ffdd146827eee5bcff20bc55e8fa
```

从您的注册表复制摘要（Docker Hub 在标签旁边显示它）或使用标准 OCI 工具（如 `docker buildx imagetools inspect <reference>`）读取它。对于仍然使用标签而不是摘要的任何外部 OCI 引用，Docker Agent 会记录启动警告。

`handoffs` 和 `force_handoff` 中的外部引用具有相同的每次运行成本，因此也将它们固定到摘要。

> [!TIP]
> 外部子代理适用于任何 OCI 兼容的注册表。有关注册表引用的更多信息，请参阅[代理分发](/ai/docker-agent/concepts/distribution/)。
>
> 有关混合本地和外部子代理的完整示例，请参阅 [`examples/sub-agents-from-registry.yaml`](https://github.com/docker/docker-agent/blob/main/examples/sub-agents-from-registry.yaml)。

## 由 Harness 支持的子代理

子代理可以由外部编码 CLI 支持 — Claude Code、Codex、opencode、pi 或 Command Code — 而不是模型 API。添加 `harness:` 块代替 `model:` 字段以创建 harness 子代理：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 计划和委派的编排者
    instruction: |
      分解编码任务并委派给编码代理。
    sub_agents:
      - claude-coder
      - codex-coder

  claude-coder:
    description: Claude Code 专家
    harness:
      type: claude-code
      effort: high

  codex-coder:
    description: Codex 专家
    harness:
      type: codex
```

编排者使用 `transfer_task` 像任何其他子代理一样向 harness 子代理发送工作。Docker Agent 处理编排和钩子；外部 CLI 驱动编码循环。

> [!TIP]
> **了解更多**
>
> 有关完整的字段参考、并行调度模式以及 harness 代理内不起作用的内容，请参阅[编码 Harnesses](/ai/docker-agent/features/harnesses/)。

## 示例：开发团队

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 协调开发的技术负责人
    instruction: |
      您是管理开发团队的技术负责人。
      分析请求并委派给正确的专家。
      通过在响应之前审查结果来确保质量。
    sub_agents: [developer, reviewer, tester]
    toolsets:
      - type: think

  developer:
    model: anthropic/claude-sonnet-4-5
    description: 专家软件开发者
    instruction: |
      您是一位专家开发者。编写简洁、高效的代码
      并遵循最佳实践。
    toolsets:
      - type: filesystem
      - type: shell
      - type: think

  reviewer:
    model: openai/gpt-5
    description: 代码审查专家
    instruction: |
      您审查代码的质量、安全性和可维护性。
      提供可操作的反馈。
    toolsets:
      - type: filesystem

  tester:
    model: openai/gpt-5
    description: 质量保证工程师
    instruction: |
      您编写测试并确保软件质量。运行测试
      并报告结果。
    toolsets:
      - type: shell
      - type: todo
```

## 示例：研究团队

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 研究协调者
    instruction: |
      协调研究任务。将网络搜索委派给
      研究者，将写作委派给作家。
    sub_agents: [researcher, writer]
    toolsets:
      - type: think

  researcher:
    model: openai/gpt-5
    description: 网络研究者
    instruction: 搜索网络并收集信息。
    toolsets:
      - type: mcp
        ref: docker:duckduckgo
      - type: memory
        path: ./research.db

  writer:
    model: anthropic/claude-sonnet-4-5
    description: 内容作家
    instruction: 编写清晰、结构良好的内容。
    toolsets:
      - type: filesystem
```

## 多模型团队

多代理系统的一个关键优势是为不同的角色使用不同的模型 — 为每项工作选择最佳模型：

```yaml
models:
  fast:
    provider: openai
    model: gpt-5-mini
    temperature: 0.2 # 精确

  creative:
    provider: openai
    model: gpt-5
    temperature: 0.8 # 创造性

  local:
    provider: dmr
    model: ai/qwen3 # 本地运行，无 API 成本

agents:
  analyst:
    model: fast # 便宜且快速用于分析
  writer:
    model: creative # 创造性用于内容
  helper:
    model: local # 简单任务免费
```

## 共享工具

像 `todo` 这样的工具可以在代理之间共享以进行协作任务跟踪：

```yaml
toolsets:
  - type: todo
    shared: true # 所有代理看到相同的待办事项列表
```

## 最佳实践

- **保持代理专注** — 每个代理应该有一个明确、狭窄的角色
- **编写清晰的描述** — 协调者使用描述来决定委派给谁
- **提供最少的工具** — 只给每个代理其特定角色所需的工具
- **在需要时使用思考工具** — 对于没有原生推理的模型，给协调者提供思考工具，以便他们对委派进行推理。具有内置思考的模型（例如，通过 `thinking_budget`）不需要它
- **使用正确的模型** — 对复杂推理使用功能强大的模型，对简单任务使用便宜的模型
- **选择正确的模式** — 对分层任务委派使用 `sub_agents`，对管道工作流和对话路由使用 `handoffs`

> [!NOTE]
> **超越 Docker Agent**
>
> 为了与其他代理框架的互操作性，Docker Agent 支持 [A2A 协议](/ai/docker-agent/features/a2a/)，并可以通过 [MCP 模式](/ai/docker-agent/features/mcp-mode/)公开代理。
