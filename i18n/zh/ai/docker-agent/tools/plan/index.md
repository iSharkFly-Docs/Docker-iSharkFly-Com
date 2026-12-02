---
title: 计划工具
description: 用于多智能体协作的共享持久草稿板。
---

# 计划工具

_用于多智能体协作的共享持久草稿板。_

## 概述

计划工具为智能体提供命名文档的共享持久草稿板。多智能体配置中加载 `plan` 工具集的任何智能体都可以读写相同的计划，这些计划在会话之间保留。这使得可以直接连接规划智能体（勾画工作）和一个或多个执行智能体（使用它），而无需任何自定义工具连接。

计划存储为 Docker Agent 数据目录（默认 `~/.cagent/plans/`）中的 JSON 文件。共享进程的智能体在单个互斥锁上序列化，每次写入或删除还额外持有计划目录中哨兵文件的建议锁，因此*单独* Docker Agent 进程中的写入者也被序列化：并发编辑永远不能静默地相互覆盖，过时的修订版本总是以确定性的版本冲突失败。写入是原子的（临时文件 + 重命名），因此读取者永远不会观察到部分内容。

## 配置

```yaml
toolsets:
  - type: plan
```

不需要额外选项。在其工具集中包含 `type: plan` 的所有智能体共享相同的计划。

## 可用工具

| 工具                    | 描述                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------- |
| `write_plan`            | 按名称创建或更新共享计划。替换整个计划内容——先读取它以保留您想保留的内容。每次写入增加修订号。 |
| `read_plan`             | 按名称读取共享计划，包括其标题、内容、作者、状态、修订号和最后更新时间戳。 |
| `list_plans`            | 列出所有共享计划及其名称、标题、作者、状态、修订和最后更新时间戳。 |
| `delete_plan`           | 按名称删除共享计划。                                                                     |
| `update_plan_from_file` | 从磁盘上的文件获取新内容来创建或更新计划，而不是内联。与 `export_plan_to_file` 配合使用以编辑大型计划而无需重新发送其整个正文。 |
| `export_plan_to_file`   | 将计划的内容写入文件。内容写入磁盘而**不**作为工具输出返回，因此具体化计划不消耗令牌。 |
| `set_plan_status`       | 设置计划的自由格式状态而不重写其正文。计划必须已存在。 |
| `get_plan_status`       | 读取计划的状态和当前修订而不获取其正文。                  |

### 使用基于文件的修订进行廉价编辑

每次修订重新发送整个计划是昂贵的。基于文件的工具让
智能体编辑计划而不支付其正文的输入令牌成本：

1. `export_plan_to_file` 将当前计划内容写入路径。内容
   写入磁盘而**不**返回。
2. 智能体使用其文件系统工具就地编辑该文件。
3. `update_plan_from_file` 将文件的新内容提交为下一个修订。

### 自由格式状态

每个计划携带一个自由格式的 `status` 字符串。没有固定词汇表：
在系统提示中定义您自己的（例如 `idle`、`in-progress`、`blocked`、
`done`、`canceled`）。使用 `get_plan_status` 和 `set_plan_status` 独立于正文读写它，
或将 `status` 传递给 `write_plan` 和
`update_plan_from_file`。TUI 在计划标题旁边显示状态。

### 乐观锁定

当多个会话编辑同一计划时，并发写入可能会静默地
相互覆盖。每次读取返回一个 `revision` 号；将您
最后读取的值作为 `last_known_revision` 传递给 `write_plan`、`update_plan_from_file`、
`set_plan_status` 或 `delete_plan`。如果计划自那以后发生了变化（其当前
修订不再匹配），写入被拒绝并返回版本冲突
错误，调用者应该重新读取计划并重试。修订检查和
写入在存储的跨进程文件锁下发生，因此即使竞争的写入者在不同的 Docker
Agent 进程中运行，冲突也能可靠地检测到。省略 `last_known_revision` 以无条件写入（最后
写入者获胜）。

### 计划名称

计划名称必须匹配模式 `[a-z0-9][a-z0-9_-]*`（小写字母、数字、`-`、`_`）。这是结构上强制的，因此两个不同的输入永远不能折叠到同一文件上，路径遍历在构造上是不可能的。

### 计划字段

每个计划文档包含：

| 字段      | 描述                                               |
| ---------- | --------------------------------------------------------- |
| `name`     | 计划的唯一 slug 名称                               |
| `title`    | 简短的人类可读标题（可选）                   |
| `content`  | 完整的 Markdown 或自由格式计划文本                  |
| `author`   | 标识谁最后写入计划的自由格式标签       |
| `status`   | 自由格式生命周期标签（可选），例如 `in-progress`  |
| `revision` | 单调递增的版本计数器，每次写入时增加 |
| `updatedAt`| 最后写入的 ISO 8601 时间戳                      |

## 示例

两个智能体在共享计划上协作——架构师起草它，构建者完善它：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 协调器
    instruction: |
      在架构师和构建者之间路由工作。
    handoffs: [architect, builder]

  architect:
    model: anthropic/claude-sonnet-4-5
    description: 起草高级计划
    instruction: |
      使用 list_plans 和 read_plan 检查现有计划，然后使用 write_plan
      创建或修改一个。写入前始终先读取。完成后，移交
      给构建者。
    toolsets:
      - type: plan
    handoffs: [builder]

  builder:
    model: openai/gpt-4o
    description: 向计划添加实现步骤
    instruction: |
      使用 read_plan 读取架构师的计划，然后使用 write_plan 附加
      具体的实现步骤。写入前始终先读取。完成后，
      移交回 root。
    toolsets:
      - type: plan
    handoffs: [root]
```

请参阅 [`examples/shared_plan.yaml`](https://github.com/docker/docker-agent/blob/main/examples/shared_plan.yaml) 获取完整的工作示例。

## 错误处理

- `read_plan` 在计划不存在时返回明确的"not found"错误，与任何其他 I/O 错误不同，因此调用者可以区分"计划缺失"和"计划不可读"。
- `list_plans` 跳过损坏的条目，但在 `warnings` 字段中报告它们，以便智能体可以检测并从错误状态恢复（例如，通过调用 `delete_plan`）。
- `delete_plan` 可以删除损坏的计划以从错误状态恢复。

## 从主机管理计划

共享计划也可以使用 [`docker agent plans`](/ai/docker-agent/features/cli/#docker-agent-plans) 命令组在会话外部检查和管理：list、get、create、update、set status、export 和 delete——具有与工具相同的乐观锁定语义（`--expected-version` 保护写入，过时的版本以退出代码 3 失败；`--force` 无条件写入）。

```bash
$ docker agent plans list
$ docker agent plans get release > plan.md
$ docker agent plans update release --file ./plan.md --expected-version 1
```

### TUI 中的 `/plans` 浏览器

在全屏 TUI 内，`/plans` 斜杠命令（也在 <kbd>Ctrl</kbd>+<kbd>K</kbd> 命令面板中）打开智能体使用的同一存储的计划浏览器，因此同一进程中智能体所做的更改立即出现。列表显示每个共享计划及其范围、名称、状态、版本、最后更新时间和标题。

快捷键：

| 键 | 操作 |
| --- | ------ |
| <kbd>↑</kbd>/<kbd>↓</kbd>，鼠标 | 导航；<kbd>Enter</kbd> 或双击打开带有完整元数据和可滚动 markdown 内容的详细视图 |
| <kbd>/</kbd> | 按名称、标题、状态或范围过滤（<kbd>Esc</kbd> 离开过滤模式） |
| <kbd>r</kbd> | 在浏览器或详细视图中从存储刷新，包括来自其他进程的更改 |
| <kbd>x</kbd> | 将选定计划导出到会话工作目录中的 `<name>.md`。现有文件永远不会被覆盖——导出失败并显示通知 |
| <kbd>s</kbd> | 通过小输入对话框设置计划的自由格式状态 |
| <kbd>e</kbd> | 在 `$VISUAL`/`$EDITOR` 中编辑计划内容 |
| <kbd>n</kbd> | 创建新计划：选择名称，然后在 `$VISUAL`/`$EDITOR` 中起草内容（空草稿中止） |
| <kbd>d</kbd> | 在命名计划及其版本的确认后删除计划 |
| <kbd>Esc</kbd> | 关闭详细视图 / 浏览器 |

每个变更都由屏幕上显示的版本保护（与 `last_known_revision` 相同的乐观锁定）：如果智能体在此期间更改了计划，写入被拒绝，通知报告当前版本，较新的内容保持完整并重新读入浏览器，编辑草稿保存在临时文件中，因此不会丢失任何内容。当同一进程中的智能体写入、重新设置状态或删除计划时，浏览器也会实时刷新。来自其他进程的更改需要显式刷新；没有自动轮询或文件监视器。在精简 TUI 中，没有覆盖层，`/plans` 不可用。

### 可选的计划侧边栏

在 `/settings` → **外观** → **侧边栏部分**下启用 **Plans** 以在聊天旁边保持共享计划可见。默认关闭，作为全局用户偏好保存，与智能体 YAML 分开：

```yaml
# ~/.config/cagent/config.yaml
settings:
  layout:
    show_plans: true
```

完整的左/右侧边栏按最后更新时间列出最多五个共享计划，最新的在前（未知时间戳在后，平局按名称排序），加上 **All plans** 打开浏览器。自由格式状态显示时没有活动/已完成分类。单击左键计划行以在显示的修订版本上直接在 `$VISUAL`/`$EDITOR` 中打开它；过时的修订被拒绝，较新的内容被保留。编辑只更改文档——它永远不会批准计划、执行其步骤或授权工具写入。

顶部/底部布局和窄或折叠的侧边栏带显示紧凑的 `Plans (N) - open /plans` 计数和浏览器快捷方式，而不是单独的行。当前进程中的计划事件和本地编辑刷新共享元数据；使用侧边栏的 **Refresh plans** 操作或浏览器/详细视图中的 <kbd>r</kbd> 进行跨进程更改。该部分在精简模式和 `--sidebar=false` 时隐藏；`/plans` 和命令面板在完整 TUI 中即使该部分关闭也仍然可用。请参阅[计划侧边栏](/ai/docker-agent/features/tui/#plans-sidebar)了解详情。

> [!TIP]
> **Plan vs. Todo vs. Tasks**
>
> 对于多个智能体协作的共享自由格式文档（设计文档、需求、工作项），使用 **plan**。对于轻量级的会话内任务列表，使用 [todo](/ai/docker-agent/tools/todo/)。对于具有优先级和依赖关系的结构化持久任务数据库，使用 [tasks](/ai/docker-agent/tools/tasks/)。
