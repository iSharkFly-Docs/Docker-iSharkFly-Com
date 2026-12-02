---
title: 用户设置
description: "~/.config/cagent/config.yaml 中全局设置块的完整参考：主题、布局、YOLO、声音、快照、权限、钩子、键绑定以及它们如何与代理配置和 CLI 标志交互。"
---

# 用户设置

_用户配置文件中全局设置块的完整参考。_

## 设置位置

Docker Agent 读取单个用户级别配置文件，独立于任何代理 YAML：

```text
~/.config/cagent/config.yaml
```

其中的 `settings:` 块保存适用于您运行的每个代理的首选项 — 外观、行为、通知和一些全局安全默认值。`settings:` 下的所有内容都是可选的；未设置的字段回退到文档记录的默认值。

```yaml
# ~/.config/cagent/config.yaml
settings:
  theme: dracula
  lean: false
  sound: true
```

您很少需要手动编辑此文件。大多数字段通过 TUI 的 `/settings` 对话框管理（**外观**、**行为**、**通知**选项卡）— 在那里按 <kbd>Enter</kbd> 应用并保存更改。精简 TUI 有一个较小的内联 `/settings` 面板，只有相关的行为设置：引导或排队消息、默认工具自动批准、自动快照、缓存稳定提示、缓存未命中警告、默认精简 UI、完成声音及其持续时间阈值、图像渲染、启动横幅、分割差异以及完整或最后 10 行写入文件预览。它没有主题、侧边栏或选项卡设置。使用箭头键或 <kbd>Space</kbd> 更改值，<kbd>Enter</kbd> 保存，或 <kbd>Esc</kbd> 取消。标记为**下次启动**的设置不会更改当前会话。一些字段（`permissions`、`hooks`、`keybindings`）没有对话框 UI，只能通过直接编辑文件设置。

> [!NOTE]
> 此页面记录 `settings:`。用户配置文件在 `settings:` 之外还有顶级部分 — `aliases:`、`providers:`、`board:`、`credential_helper:`、`sandbox_allowlist:` — 此处不涵盖。

## 设置参考

| 设置 | 类型 | 默认值 | 描述 |
| --- | --- | --- | --- |
| `hide_tool_results` | boolean | `false` | 在 TUI 中默认隐藏工具调用结果。镜像 `--hide-tool-results` 标志和 <kbd>Ctrl</kbd>+<kbd>O</kbd> 切换。 |
| `expand_thinking` | boolean | `false` | 以展开而非折叠的方式开始新会话的思考/工具块。 |
| `split_diff_view` | boolean | `true` | 并排渲染文件编辑差异，而非统一视图。 |
| `render_images` | boolean | `true` | 使用 Kitty 图形协议在 TUI 中渲染图像。适用于工具结果图像和代理响应中的 Markdown 图像。当终端不支持 Kitty 时自动禁用。 |
| `show_banner` | boolean | `true` | 在空对话中显示 ASCII 艺术启动横幅。适用于完整 TUI 和[精简 TUI](/ai/docker-agent/features/tui/#lean-tui)。从 `/settings` 的**外观**选项卡管理。 |
| `theme` | string | `default` | 主题名称，从内置主题或 `~/.cagent/themes/<name>.yaml` 加载。特殊值 `auto` 跟随终端的亮/暗背景。参见[主题](/ai/docker-agent/features/tui/#theming)。 |
| `theme_dark` | string | `default` | 当 `theme: auto` 且终端背景为暗色时应用的主题。 |
| `theme_light` | string | `default-light` | 当 `theme: auto` 且终端背景为亮色时应用的主题。 |
| `YOLO` | boolean | `false` | 全局选择 `autonomous` 安全后备。不匹配的调用被自动批准，但拒绝规则、会话范围的询问规则、`tool_guard` 和 `preempt_yolo` 钩子仍然可以阻止或提示。镜像 `--yolo` 标志和 `/yolo` 命令。`safety: autonomous` 的旧版别名；当两者都设置时，`safety` 优先。 |
| `safety` | string | _未设置_ | 新会话的默认[安全模式](/ai/docker-agent/configuration/permissions/#safety-modes)：`strict`、`balanced`、`restricted` 或 `autonomous`（任何其他值都会使配置加载失败）。优先于旧版 `YOLO` 标志。在没有给出显式 `--safety`/`--yolo` 标志和别名安全选项时应用；优先于代理 YAML 的 `agents.<name>.safety` / `runtime.safety` 默认值。永不更改恢复会话的模式。 |
| `lean` | boolean | `false` | 使[精简 TUI](/ai/docker-agent/features/tui/#lean-tui)（简化、最小化界面）成为交互式运行的默认选择，而非完整 TUI。 |
| `tab_title_max_length` | int | `20` | 选项卡标题的最大显示长度；较长的标题用省略号截断。 |
| `lean_full_file_preview` | boolean | `false` | 在精简 TUI 中显示整个流式文件写入，而非最后 10 行文件。由精简 `/settings` 面板中的**写入文件预览**管理。 |
| `restore_tabs` | boolean | `false` | 启动 TUI 时恢复先前打开的选项卡。 |
| `sound` | boolean | `false` | 在任务成功或失败时播放通知声音。 |
| `sound_threshold` | int | `10` | 任务必须运行的最小秒数，之后才会播放成功声音（失败总是播放）。 |
| `snapshot` | boolean | `false` | 全局在轮次边界启用自动影子 git 快照。参见[快照](/ai/docker-agent/features/snapshots/)。 |
| `cache_stable_prompts` | boolean | `false` | 将变化的可信上下文（日期、环境信息、动态提示文件）保留在冻结的系统前缀之外，改为追加时间顺序更新，提高长会话的提示缓存命中率。 |
| `warn_on_cache_miss` | boolean | `false` | 当会话中第一次之后的模型调用报告没有缓存输入令牌（提示缓存未命中）时警告。从 `/settings` 的**通知**选项卡管理。 |
| `busy_send_mode` | string | `steer` | 代理工作时发送消息会发生什么：`steer` 将其注入正在进行的流；`queue` 保留它直到当前轮次结束。 |
| `interrupt_confirmation` | string | `always` | 控制 <kbd>Esc</kbd> 键如何中断正在运行的流：`always`（默认）显示确认对话框；`double-tap` 需要在 1 秒内按两次 <kbd>Esc</kbd>；`none` 立即中断而无需确认。从 `/settings` 的**行为**选项卡管理。 |
| `permissions` | object | _未设置_ | 全局工具权限规则（`allow` / `ask` / `deny`），与代理级别和会话级别权限合并。参见[权限](/ai/docker-agent/configuration/permissions/#global-permissions)。 |
| `hooks` | object | _未设置_ | 适用于每个代理的全局生命周期钩子，与代理配置和 CLI 钩子叠加。参见[全局（用户级别）钩子](/ai/docker-agent/configuration/hooks/#global-user-level-hooks)。 |
| `keybindings` | array | _未设置_ | 重新映射 TUI 键盘快捷键。有关完整的操作和语法列表，请参见[自定义键绑定](/ai/docker-agent/features/tui/#custom-keybindings)。 |
| `layout` | object | _未设置_ | 侧边栏位置和部分可见性。参见下面的[布局设置](#布局设置)。 |

## 布局设置

`layout` 自定义 TUI 的侧边栏。零值（省略的 `layout:` 块，或留空的任何字段）是默认值：侧边栏在右侧，除**计划**外所有部分可见，正常间距。

| 字段 | 类型 | 默认值 | 描述 |
| --- | --- | --- | --- |
| `sidebar_position` | string | `right` | `right`、`left`、`top` 或 `bottom`。左/右保持完整的垂直侧边栏；上/下渲染紧凑的水平带。 |
| `section_spacing` | string | `normal` | `compact`、`normal` 或 `relaxed` — 侧边栏部分之间的空行数。 |
| `hide_session_path` | boolean | `false` | 隐藏工作目录（会话路径）行，包括其 git 分支。 |
| `hide_usage` | boolean | `false` | 隐藏令牌使用部分。 |
| `hide_agents` | boolean | `false` | 隐藏代理部分。 |
| `active_agents_only` | boolean | `false` | 在代理部分（和上/下带）中仅显示当前会话中活动的代理，而非整个配置的团队。代理部分隐藏时忽略。 |
| `hide_tools` | boolean | `false` | 隐藏工具部分。 |
| `show_plans` | boolean | `false` | 显示共享计划的[计划侧边栏部分](/ai/docker-agent/features/tui/#plans-sidebar)。完整的左/右侧边栏列出五个最近更新的计划；紧凑布局显示计数和浏览器快捷方式。 |
| `hide_todos` | boolean | `false` | 隐藏待办事项部分。 |

```yaml
settings:
  layout:
    sidebar_position: left
    section_spacing: compact
    hide_usage: true
    show_plans: true
```

在 `/settings` → **外观** → **侧边栏部分**下启用**计划**，或如上所示设置 `settings.layout.show_plans: true`。这是全局用户首选项，不是代理配置字段或每会话计划。它显示与 `/plans` 和 `docker agent plans` 相同的共享计划存储，不将自由格式状态分类为活动或已完成。该部分在精简模式和 `--sidebar=false` 时保持隐藏。

## 完整示例

```yaml
# ~/.config/cagent/config.yaml
settings:
  theme: auto
  theme_dark: dracula
  theme_light: default-light
  lean: false
  expand_thinking: false
  split_diff_view: true
  render_images: true
  show_banner: true
  hide_tool_results: false
  sound: true
  sound_threshold: 10
  snapshot: true
  cache_stable_prompts: true
  warn_on_cache_miss: true
  busy_send_mode: queue
  interrupt_confirmation: double-tap
  restore_tabs: true
  tab_title_max_length: 24
  layout:
    sidebar_position: right
    section_spacing: normal
  permissions:
    deny:
      - "shell:cmd=sudo*"
    allow:
      - "read_*"
  hooks:
    session_start:
      - type: command
        command: "~/.config/cagent/hooks/session-start.sh"
  keybindings:
    - action: "commands"
      keys: ["f2", "ctrl+k"]
```

## 优先级规则

用户设置是**低优先级**来源：它们建立默认值，任何更具体的东西都会优先。

- **CLI 标志优先于用户设置 — 除了普通布尔标志从 `true` 变为 `false`。** 在 `docker agent run` 标志镜像设置的地方，仅对该运行传递标志优先于设置，标志永不修改保存的用户配置文件。这对 `--lean` / `lean`、`--theme` / `theme` 和安全标志 `--safety` / `--yolo`（见下文）适用，它们跟踪标志是否在命令行上显式传递。`--hide-tool-results` / `hide_tool_results` 不是：它是没有"这是否显式设置"跟踪的普通布尔值，所以传递 `--hide-tool-results=false` 不能为该运行关闭保存的 `hide_tool_results: true` 设置 — 保存的 `true` 获胜并重新应用在标志之上。传递标志打开它无论保存的设置如何都能如预期工作。
- **安全有自己的完全指定链。** 对于**新**会话，按以下顺序第一个来源优先：显式 `--safety` 标志 > 显式 `--yolo` 标志 > 别名 `safety`/`yolo` 选项 > `settings.safety`/`settings.YOLO` > 代理 YAML 的 `agents.<name>.safety` > 代理 YAML 的 `runtime.safety` > 内置默认值（只读工具自动批准，其他所有内容都询问）。在每个范围内，`safety` 字段优先于旧版 `YOLO`/`yolo` 布尔值。因此，您的设置击败代理作者在 YAML 中声明的任何内容 — 从文件、URL 或 OCI 注册表加载的代理配置永远不能覆盖您的 `settings.safety`、别名选项或 CLI 标志。显式 `--yolo=false` 为该运行抑制保存的 `YOLO: true` / 别名 `yolo`（其他设置和 YAML 默认值仍然适用）。**恢复的会话保持其存储的模式**：设置和别名默认值永不触及它们；只有显式 `--safety` 或 `--yolo` 标志覆盖恢复。参见[安全模式](/ai/docker-agent/configuration/permissions/#safety-modes)。
- **别名位于 CLI 标志和用户设置之间。** [别名](/ai/docker-agent/features/cli/#docker-agent-alias)（`docker agent alias add ...`）可以捆绑自己的 `yolo`、`safety`、`model`、`hide_tool_results` 和 `sandbox` 默认值；当相应标志未显式传递时它们适用，与用户设置的方式相同，但在用户设置之后解析，因此别名自己的选择优先于您的全局默认值。
- **权限被合并，而非覆盖。** 全局 `settings.permissions` 和代理自己的 `permissions:` 在评估前组合成单一的 `deny` → `allow` → `ask` 模式集 — 全局拒绝始终阻止，无论代理配置允许什么。参见[合并行为](/ai/docker-agent/configuration/permissions/#merging-behavior)。
- **钩子是叠加的，而非覆盖的。** 对于给定的生命周期事件，来自代理配置、`settings.hooks`、`hooks.d/` 放置文件和 `--hook-*` CLI 标志的钩子**全部**按该顺序运行。全局钩子不能被单个代理抑制。
- **其他一切都是普通默认值。** 没有 CLI 或代理配置等效项的字段（`sound`、`sound_threshold`、`restore_tabs`、`tab_title_max_length`、`split_diff_view`、`render_images`、`show_banner`、`cache_stable_prompts`、`warn_on_cache_miss`、`busy_send_mode`、`keybindings`、`layout`）只来自 `settings:`（或写入它的 `/settings` 对话框）— 没有什么可以按运行覆盖它们。
