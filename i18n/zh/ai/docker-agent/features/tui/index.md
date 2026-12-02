---
title: 终端 UI (TUI)
description: Docker Agent 的默认界面是一个功能丰富的交互式终端 UI，支持文件附件、主题、会话管理等功能。
---

# 终端 UI (TUI)

_Docker Agent 的默认界面是一个功能丰富的交互式终端 UI，支持文件附件、主题、会话管理等功能。_

![Docker Agent TUI 展示交互式代理会话](/assets/ai/docker-agent/demo.gif)

## 启动 TUI

完整 TUI 和精简 TUI 都会在启动时聊天为空时显示居中的 ASCII 艺术 Docker Agent 横幅。一旦代理开始响应或配置了自定义欢迎消息，横幅会自动隐藏。您可以在 `/settings` 的 **外观** 选项卡中完全禁用横幅，或在[用户设置](/ai/docker-agent/configuration/user-settings/)中设置 `show_banner: false`。

```bash
# 使用配置启动
$ docker agent run agent.yaml

# 使用初始消息启动
$ docker agent run agent.yaml "帮我重构这段代码"

# 自动批准所有工具调用
$ docker agent run agent.yaml --yolo

# 启用调试日志
$ docker agent run agent.yaml --debug

# 覆盖状态栏和窗口标题中显示的应用程序名称
$ docker agent run agent.yaml --app-name "我的项目"

# 预选颜色主题
$ docker agent run agent.yaml --theme dracula

# 隐藏侧边栏（无法通过 Ctrl+B 重新启用）
$ docker agent run agent.yaml --sidebar=false

# 禁用特定斜杠命令
$ docker agent run agent.yaml --disable-commands="/cost,/eval,/model"

# 以只读模式打开以查看过去的会话而不发送新消息
$ docker agent run agent.yaml --session -1 --session-read-only

# 此次运行使用精简 TUI
$ docker agent run agent.yaml --lean
```

### 精简 TUI

文件写入使用工具的显示标题（例如 **Write**），并在工具参数流入时预览文件内容，根据文件名进行主题感知的语法高亮。未知文件类型保持纯文本。默认情况下，预览跟随文件的最后 10 行。按 <kbd>Ctrl</kbd>+<kbd>O</kbd> 在当前会话中切换紧凑（最后 10 行）和完整（全部内容）预览。

精简 TUI 使用简化的终端界面，chrome 最小化。要使其成为交互式运行的默认设置，在用户配置中设置 `lean`：

```yaml
# ~/.config/cagent/config.yaml
settings:
  lean: true
```

精简 TUI 支持代理运行时的**转向**和**后续**。按 <kbd>Enter</kbd> 转向活动回合，或按 <kbd>Alt</kbd>+<kbd>Enter</kbd> 将消息排队作为当前回合完成后的单独回合。

精简 TUI 支持一组集中的斜杠命令：`/new`、`/sessions`、`/compact`、`/model`、`/effort`、`/copy`、`/clear`、`/settings`、`/help`、`/exit`（别名：`/quit`），以及任何代理定义的命令。

用 `!` 作为消息前缀可直接作为 shell 命令运行，无需通过代理 — 例如 `!git status`。

输入 `@` 打开模糊搜索的文件补全菜单（遵循 `.gitignore`）。

## 终端状态指示器

在支持 [OSC 7501 程序状态协议](https://www.superlogical.com/rex/docs/build/program-status)的终端中，Docker Agent 自动报告正在工作、等待批准或输入、已完成或失败的状态。

## 斜杠命令

在会话中输入 `/` 查看可用命令，或按 <kbd>Ctrl</kbd>+<kbd>K</kbd> 打开命令面板：

| 命令            | 描述                                                                          |
| ------------------ | ------------------------------------------------------------------------------------ |
| `/new`             | 开始新对话（用法：`/new [dir]`） |
| `/clear`           | 清除当前对话（保留会话，删除消息）                         |
| `/compact`         | 总结并压缩对话历史                                       |
| `/fork`            | 将当前会话分叉到新分支                                           |
| `/copy`            | 将整个对话复制到剪贴板                                            |
| `/copy-last`       | 仅将最后一条助手消息复制到剪贴板                                    |
| `/undo`            | 从最新快照恢复文件更改（仅在启用快照时）      |
| `/snapshots`       | 列出捕获的快照（仅在启用快照时）                            |
| `/export`          | 将会话导出为 HTML                                                           |
| `/sessions`        | 浏览和加载过去的会话                                                        |
| `/plans`           | 浏览和管理每个[共享计划](/ai/docker-agent/tools/plan/) |
| `/model`           | 更改当前代理的模型                                               |
| `/effort`          | 设置当前模型的推理努力级别 |
| `/settings`        | 管理外观、行为和通知偏好                           |
| `/yolo`            | 切换自动工具调用批准                                                  |
| `/title`           | 设置或重新生成会话标题                                                      |
| `/attach`          | 将文件附加到您的消息                                                        |
| `/shell`           | 打开 shell                                                                         |
| `/star`            | 收藏/取消收藏当前会话                                                      |
| `/context`         | 显示上下文窗口分解 |
| `/drop`            | 从会话上下文中删除附加文件 |
| `/cost`            | 显示此会话的成本分解 |
| `/eval`            | 创建评估报告                                                          |
| `/pause`           | 暂停/恢复运行时循环 |
| `/tools`           | 显示每个工具集及其暴露的工具                  |
| `/skills`          | 列出当前代理可用的技能                                           |
| `/toolset-restart` | 强制命名工具集的监督器驱动重连 |
| `/permissions`     | 检查和编辑工具权限规则                                               |
| `/speak`           | 通过 OpenAI 实时 API 进行语音输入（仅 macOS；需要 `OPENAI_API_KEY`）           |
| `/exit`            | 退出应用程序（别名：`/quit`、`/q`）                                        |

斜杠命令（内置和命名的）输入后立即执行。代理工作时发送的常规聊天消息默认转向到正在进行的流中。

代理定义的命令在代理 YAML 的 `commands:` 下配置 — 参见[自定义命令](/ai/docker-agent/configuration/commands/)了解完整参考。

### 语音输入 (`/speak`)

在 macOS 上的完整 TUI 中，`/speak` 捕获麦克风音频并直接发送到 OpenAI 的实时 API 进行转录。它不是本地或系统提供的语音识别。

Docker 的模型网关目前**不**支持 `/speak`。即使您的聊天使用网关，语音输入也需要在**启动 Docker Agent 之前**设置单独的 OpenAI API 密钥在 `OPENAI_API_KEY` 环境变量中：

```bash
export OPENAI_API_KEY=your_openai_api_key
docker agent run agent.yaml
```

运行 `/speak` 开始语音输入。按 <kbd>Enter</kbd> 完成转录并在最终文本到达后发送消息。按 <kbd>Escape</kbd> 取消而不发送。

### 计划侧边栏

可选的**计划**部分默认关闭。在 `/settings` → **外观** → **侧边栏部分**中启用，或在您的全局[用户设置](/ai/docker-agent/configuration/user-settings/)中：

```yaml
# ~/.config/cagent/config.yaml
settings:
  layout:
    show_plans: true
```

### 代理面板

侧边栏的**代理**部分列出团队中的每个代理，有两种显示模式可在 `/settings` 中的**侧边栏信息模式**中选择：

- **紧凑**（默认）— 当前代理显示为焦点**卡片**，其他代理显示为紧凑的**两行行**。
- **详细**— 每个代理显示为响应式卡片，带有标记的**努力**、**上下文**和**成本**指标。

#### 代理检查器

打开只读**代理检查器**以检查任何代理的完整配置及其实时状态：

- **右键单击任何代理**（卡片或行）打开检查器而不切换到它。
- **<kbd>Ctrl</kbd>+左键单击任何代理**执行相同操作。
- **左键单击**始终切换到代理。

### 代理委托反馈

当父代理调用 `transfer_task` 将工作委托给子代理时，TUI 在侧边栏和聊天中都提供实时视觉反馈。

**侧边栏 — 传输框：** 委托开始后，动画**传输**框出现在代理名册下方，显示移交方向：

```text
╭─ 传输 ─────────────────╮
│  parent  ●──────►  child   │
╰────────────────────────────╯
```

**侧边栏 — 返回框：** 当子代理完成并将控制权返回给父代理时，简短的**返回**框动画显示相反方向：

```text
╭─ 返回 ───────────────────╮
│  child  ●──────►  parent   │
╰────────────────────────────╯
```

**聊天 — 返回过渡：** 聊天显示两个代理徽章之间的单行静态过渡：

```text
[child]  将控制权返回给  [parent]
```

### 上下文使用量表

侧边栏令牌使用部分显示的上下文百分比，以及精简 TUI 状态行中的填充条，当活动会话接近自动压缩阈值时都会颜色升级：

| 状态   | 颜色  | 触发器 |
| ------- | ------ | ------- |
| 正常  | (默认) | 使用率低于压缩阈值的 75% |
| 警告 | 橙色 | 使用率达到或超过压缩阈值的 75% |
| 危急 | 红色   | 使用率达到或超过压缩阈值的 95% |

### 思考和工具详情

推理/思考块默认折叠，带有 `Thinking` 标题徽章。折叠时，TUI 显示简短预览和紧凑工具摘要。展开块以查看完整的思考内容和真实的工具渲染器。

要使新会话默认展开思考/工具块，在用户配置中设置 `expand_thinking`：

```yaml
# ~/.config/cagent/config.yaml
settings:
  expand_thinking: true
```

### Mermaid 图表

TUI 内联渲染 Mermaid 图表块，而不是显示原始语法。当助手消息包含带 ` ```mermaid ` 标签的围栏代码块时，TUI 解析图表并直接在对话中绘制 ASCII 表示：

| 图表类型                                   | 支持                                           |
| ---------------------------------------------- | ------------------------------------------------- |
| `graph` / `flowchart`                          | ✅ 内联渲染                                 |
| `sequenceDiagram`                              | ✅ 内联渲染                                 |
| `stateDiagram` / `stateDiagram-v2`             | ✅ 内联渲染 |
| 其他类型（`classDiagram`、`erDiagram`、…） | 回退到语法高亮的代码块     |

### LaTeX 数学渲染

TUI 将 LaTeX 数学表达式渲染为终端友好的 Unicode 文本。当助手消息包含内联数学（由 `$…$` 分隔）或显示数学（由 `$$…$$` 分隔）时，TUI 将支持的 LaTeX 命令转换为其 Unicode 等效项。

支持的功能包括：

- 希腊字母（`\alpha`、`\beta`、`\gamma`、…）
- 数学运算符（`\times`、`\div`、`\pm`、`\oplus`、…）
- 关系（`\le`、`\ge`、`\approx`、`\equiv`、…）
- 集合运算符（`\cap`、`\cup`、`\subset`、`\in`、…）
- 微积分符号（`\int`、`\sum`、`\prod`、`\partial`、`\nabla`、…）
- 箭头和逻辑（`\to`、`\implies`、`\forall`、`\exists`、…）
- 上标和下标（例如 `x^2`、`a_i`）
- 分数（`\frac{a}{b}`）、平方根（`\sqrt{x}`）和矩阵
- 常用函数（`\sin`、`\cos`、`\log`、`\lim`、…）

### Markdown 图像

TUI 使用 Kitty 图形协议获取并渲染代理响应中引用的图像。当助手消息包含标准 Markdown 图像引用时，TUI 在后台下载图像并在引用点内联显示它。

仅解析 `http://`、`https://` 和 `data:image/…;base64,…` URI。

### 快照、`/undo` 和 `/snapshots`

在 `~/.config/cagent/config.yaml` 中全局启用影子 git 快照：

```yaml
settings:
  snapshot: true
```

启用后，Docker Agent 在回合边界记录文件系统快照。TUI 暴露两个操作这些快照的斜杠命令：

- **`/undo`** 从最近的快照恢复文件（后退一步）。
- **`/snapshots`** 打开对话框，显示已捕获的快照数量和每个快照中的文件数量。

参见[快照](/ai/docker-agent/features/snapshots/)了解影子 git 机制的工作原理。

## 文件附件

使用 `@` 触发器将文件内容附加到您的消息：

1. 输入 `@` 打开文件补全菜单
2. 开始输入以过滤文件（遵循 `.gitignore`）
3. 选择文件以插入引用

```bash
# 在聊天输入中：
解释 @pkg/agent/agent.go 中的代码做什么
```

代理在结构化的 `<attachments>` 块中接收完整的文件内容，而 UI 只显示引用。

## 生成的媒体

某些模型（例如 Gemini 图像输出模型如 `gemini-2.5-flash-image`）设计为直接生成图像作为其回复的一部分。

**图像落地位置。** Docker Agent 尝试将每个生成的图像保存为普通工作区文件并记录在会话清单中。

**命名。** 模型被指示尊重明确的提示文件名如 `assets/red-panda.jpg`。两条规则始终适用：

- **扩展名匹配数据。** 图像格式由提供商决定（通常是 PNG）。
- **现有文件永不被覆盖。** 名称冲突会得到破折号后缀。

### 团队上下文预算和定向压缩

`/context` 对话框还显示**实时会话**部分：当前会话加上每个当前运行的子代理会话。

选择带 <kbd>↑</kbd>/<kbd>↓</kbd> 的实时会话并按 <kbd>Enter</kbd> 显式压缩它。

## 运行时模型切换

使用 `/model` 或 <kbd>Ctrl</kbd>+<kbd>M</kbd> 在会话期间更改 AI 模型。模型切换在完整 TUI 和精简 TUI 中都有效。

1. 按 <kbd>Ctrl</kbd>+<kbd>M</kbd>（完整 TUI）或输入 `/model`（两种 TUI）
2. 从配置模型中选择或输入自定义 `provider/model`
3. 模型切换随会话保存并在重新加载时恢复

> [!TIP]
> 使用模型切换为复杂任务尝试更强大的模型，或为简单查询使用更便宜的模型 — 无需修改您的 YAML 配置。

## 可编辑消息

编辑任何先前的用户消息以分支对话。将鼠标悬停在过去的用户消息上并单击 **✎ 编辑**（或使用键盘选择它并按 <kbd>e</kbd>）来修改它 — 代理将从该点重新处理，同时保留原始会话历史。

将鼠标悬停在用户或助手消息上还会显示 **⎘ 复制** 按钮。

## 错误恢复

当代理回合失败时，TUI 在消息流中显示错误并将其持久化到会话存储。错误在重新加载后仍然存在。

每条错误消息都包含可点击的 **↻ 重试** 按钮。点击它从失败点恢复对话 — 无需重新输入您的最后一条消息。

## 会话管理

Docker Agent 自动保存您的会话。使用 `/sessions` 浏览过去的对话：

- **浏览**具有搜索和过滤功能的过去会话
- **工作区分组**：会话按 **git 仓库根目录**分组
- **收藏**重要会话使用 `/star`
- **分支**对话通过编辑任何先前的用户消息
- **恢复**会话使用 `docker agent run config.yaml --session <id>`
- **相对引用**：`--session -1` 表示最后一个会话，`-2` 表示前一个

### 会话标题编辑

自定义会话标题使其更有意义且更容易找到。

**使用 `/title` 命令：**

```bash
/title                     # 使用 AI 重新生成标题
/title 我的自定义标题     # 设置特定标题
```

**使用侧边栏：**

1. 单击侧边栏中会话标题旁边的铅笔图标（✎）
2. 输入您的新标题
3. 按 <kbd>Enter</kbd> 保存，或 <kbd>Escape</kbd> 取消

## 键盘快捷键

| 快捷键   | 操作                                          |
| ---------- | ----------------------------------------------- |
| Ctrl+K     | 打开命令面板                            |
| Ctrl+M     | 切换模型                                    |
| Ctrl+R     | 反向历史搜索（搜索先前输入） |
| Ctrl+G     | 取消反向历史搜索                   |
| Ctrl+S     | 循环到团队中的下一个代理                 |
| Shift+Tab  | 循环当前模型的思考努力级别 |
| Ctrl+1 – 9 | 直接切换到团队列表中的代理 _N_   |
| Ctrl+T     | 打开新标签页       |
| Ctrl+W     | 关闭当前标签页                           |
| Ctrl+N     | 下一个标签页                                        |
| Ctrl+P     | 上一个标签页                                    |
| Ctrl+B     | 切换侧边栏（仅完整 UI 模式） |
| Ctrl+Y     | 切换 YOLO 模式      |
| Ctrl+O     | 切换隐藏工具结果                        |
| Ctrl+Z     | 将 TUI 挂起到后台    |
| Ctrl+X     | 清除排队的消息                           |
| Escape     | 取消当前操作                        |
| Enter      | 发送消息（或代理运行时转向） |
| Alt+Enter  | 代理运行时排队后续回合 |
| Alt+Up     | 将所有待处理消息召回编辑器进行编辑 |
| Shift+Enter | 插入换行 |
| Up/Down    | 导航消息历史                        |

按 <kbd>Ctrl</kbd>+<kbd>H</kbd> 查看所有可用键盘快捷键的完整列表。

### 自定义键绑定

您可以通过在 `~/.config/cagent/config.yaml` 的 `settings` 块中添加 `keybindings` 列表来重新映射上述快捷键。每个条目将操作映射到一个或多个键组合。

```yaml
settings:
  keybindings:
    # 使用 Alt+Enter 而不是 Ctrl+J 插入换行
    - action: "editor_newline"
      keys: ["alt+enter"]
    # 允许一个操作使用多个键
    - action: "commands"
      keys: ["f2", "ctrl+k"]
    - action: "quit"
      keys: ["ctrl+q"]
```

**有效操作：**

| 操作                     | 默认值      | 描述                            |
| -------------------------- | ------------ | -------------------------------------- |
| `editor_send`              | `enter`      | 发送当前消息               |
| `editor_newline`           | `ctrl+j`     | 在输入中插入换行          |
| `quit`                     | `ctrl+c`     | 退出（打开退出确认）     |
| `switch_focus`             | `tab`        | 在面板之间切换焦点            |
| `commands`                 | `ctrl+k`     | 打开命令面板               |
| `help`                     | `ctrl+h`     | 显示帮助对话框                   |
| `toggle_yolo`              | `ctrl+y`     | 切换 YOLO 模式                       |
| `toggle_hide_tool_results` | `ctrl+o`     | 切换隐藏工具结果             |
| `cycle_agent`              | `ctrl+s`     | 循环到下一个代理                |
| `model_picker`             | `ctrl+m`     | 打开模型选择器                  |
| `clear_queue`              | `ctrl+x`     | 清除排队的消息                  |
| `suspend`                  | `ctrl+z`     | 挂起 TUI                        |
| `toggle_sidebar`           | `ctrl+b`     | 切换侧边栏                     |
| `edit_external`            | `ctrl+g`     | 在外部编辑器中编辑输入       |
| `history_search`           | `ctrl+r`     | 增量历史搜索             |

## 历史搜索

按 <kbd>Ctrl</kbd>+<kbd>R</kbd> 进入增量历史搜索模式。开始输入以过滤您之前的输入。按 <kbd>Enter</kbd> 选择匹配项，或 <kbd>Escape</kbd> 取消。

## 设置

运行 `/settings` 打开设置对话框。设置按用途分组。使用 <kbd>↑</kbd>/<kbd>↓</kbd> 导航，<kbd>←</kbd>/<kbd>→</kbd> 或 <kbd>Space</kbd> 更改值。

> [!TIP]
> **完整设置参考**
>
> 本节介绍 `/settings` 对话框。有关 `settings:` 字段的完整列表，请参阅[用户设置](/ai/docker-agent/configuration/user-settings/)。

**外观**选项卡选择主题并自定义布局：

- **侧边栏位置**：`Right`（默认）、`Left`、`Top` 或 `Bottom`
- **侧边栏信息模式**：`Compact`（默认）或 `Detailed`
- **部分间距**：`Compact`、`Normal`（默认）或 `Relaxed`
- **侧边栏部分**：切换各部分的可见性

**行为**选项卡控制忙碌消息处理、自动批准默认值、标签页恢复、自动快照、精简 UI 等。

**通知**选项卡启用完成声音并设置播放声音前的最小任务持续时间。

设置全局保存在 `~/.config/cagent/config.yaml` 中：

```yaml
# ~/.config/cagent/config.yaml
settings:
  busy_send_mode: queue # steer（默认）、queue
  layout:
    sidebar_position: left # right（默认）、left、top、bottom
    sidebar_info_mode: detailed # compact（默认，省略）、detailed
    section_spacing: compact # normal（默认）、compact、relaxed
    hide_session_path: false
    hide_usage: true
    hide_agents: false
    active_agents_only: false
    hide_tools: false
    hide_todos: false
```

## 主题

使用内置或自定义主题自定义 TUI 外观：

```bash
# 打开设置并在外观下选择主题
/settings
```

### 内置主题

`default`、`default-light`、`catppuccin-latte`、`catppuccin-mocha`、`dracula`、`gruvbox-dark`、`gruvbox-light`、`nord`、`one-dark`、`solarized-dark`、`tokyo-night`

### 自动主题（匹配终端）

特殊主题 `auto` 跟随终端的明暗背景，而不是命名固定主题。在 `/settings` → 外观 → 主题中选择**自动（匹配终端）**，传递 `--theme auto`，或在用户配置中设置：

```yaml
settings:
  theme: auto
  theme_dark: default # 可选，深色背景使用的主题
  theme_light: default-light # 可选，浅色背景使用的主题
```

### 自定义主题

在 `~/.cagent/themes/` 中创建 YAML 主题文件。主题文件是**部分覆盖** — 您只需指定要更改的颜色。

```yaml
# ~/.cagent/themes/my-theme.yaml
name: "我的自定义主题"

colors:
  # 背景
  background: "#1a1a2e"
  background_alt: "#16213e"

  # 文本颜色
  text_bright: "#ffffff"
  text_primary: "#e8e8e8"
  text_secondary: "#b0b0b0"
  text_muted: "#707070"

  # 强调色
  accent: "#4fc3f7"
  brand: "#1d96f3"

  # 状态颜色
  success: "#4caf50"
  error: "#f44336"
  warning: "#ff9800"
  info: "#00bcd4"

# 可选：自定义语法高亮颜色
chroma:
  comment: "#6a9955"
  keyword: "#569cd6"
  literal_string: "#ce9178"

# 可选：自定义 markdown 渲染颜色
markdown:
  heading: "#4fc3f7"
  link: "#569cd6"
  code: "#ce9178"
```

### 应用主题

**在用户配置中**（`~/.config/cagent/config.yaml`）：

```yaml
settings:
  theme: my-theme # 引用 ~/.cagent/themes/my-theme.yaml
```

**启动时：** 传递 `--theme <name>` 给 `docker agent run` 为该会话预选主题。

**运行时：** 打开 `/settings`，在外观选项卡中选择**主题**，然后从可用主题中选择。

> [!TIP]
> **热重载**
>
> 自定义主题在您保存文件更改时自动重新加载 — 无需重启。

## 工具权限

当代理调用工具时，Docker Agent 默认显示确认对话框。您可以：

- **批准一次** — 允许此特定调用
- **始终允许** — 永久批准此会话的此工具/命令
- **拒绝** — 拒绝工具调用

> [!TIP]
> **YOLO 模式**
>
> 使用 `--yolo` 或 `/yolo` 命令自动批准所有工具调用。您也可以在会话中途切换。

## 通知

TUI 为代理警告、错误和其他运行时事件显示瞬态通知横幅。通知在短暂延迟后自动消失，除非鼠标悬停在它们上面。

| 交互 | 行为 |
| ----------- | --------- |
| 悬停       | 暂停自动消失；通知保持可见直到鼠标移开 |
| 点击       | 将通知文本复制到剪贴板 |
| ×（关闭）   | 立即消失；悬停时符号变红 |
