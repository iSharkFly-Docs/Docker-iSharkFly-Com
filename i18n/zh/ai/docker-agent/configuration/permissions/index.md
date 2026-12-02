---
title: 权限
description: 控制哪些工具可以自动执行、需要确认或被完全阻止。
---

# 权限

_控制哪些工具可以自动执行、需要确认或被完全阻止。_

## 概述

权限提供对工具执行的细粒度控制。您可以配置哪些工具是自动批准的（无需询问即可运行）、哪些需要用户确认、哪些被完全阻止。

> [!NOTE]
> **评估顺序**
>
> 权限按以下顺序评估：**拒绝 → 允许 → 询问**。拒绝模式优先，然后是允许模式，其他任何情况都落入会话的[安全模式](#安全模式)。

## 安全模式

每个会话都在**安全模式**下运行，该模式决定当没有权限规则匹配工具调用时会发生什么。运行时将每个调用标记为 `safe`（安全列表的 shell 命令如 `ls` 或 `git status`，或只读注释的工具）、`destructive`（破坏性 shell 命令如 `rm -rf`，或破坏性注释的工具）或 `unknown` — 模式基于该标签进行门控。命令分类适用于 `shell` 和 `run_background_job`：

| 模式 | safe | destructive | unknown |
| ---- | ---- | ----------- | ------- |
| `strict` | 询问 | 询问 | 询问 |
| `balanced` | **允许** | 询问 | 询问 |
| `restricted` | **允许** | 拒绝 | 拒绝 |
| `autonomous` | **允许** | **允许** | **允许** |

- **`strict`** 对每个工具调用都提示，包括只读的。只有 `allow:` 规则才能消除提示。
- **`balanced`** 静默运行安全调用并询问其他所有内容。
- **`restricted`** 是无人值守/无头运行的失败关闭配置文件：安全调用静默运行，其他所有内容**无需询问即被拒绝** — 该模式的后备永不提示。自定义规则仍然优先：`allow:` 规则可以批准破坏性/未知调用，`deny:` 规则始终阻止，会话范围的 `ask:` 规则仍然提示（`preempt_yolo` 钩子也可以）。受限是针对不需要的工具调用的深度防御，而不是安全边界 — 对于真正的隔离，请使用[沙箱模式](/ai/docker-agent/configuration/sandbox/)。
- **`autonomous`** 是旧版 `--yolo` 行为：一切都运行。只有 `deny:` 规则、会话范围的 `ask:` 规则、`tool_guard` 和 `preempt_yolo` 钩子仍然门控。

使用 `--safety` 标志选择模式（`docker-agent run --safety balanced ...`）、会话创建时的 `safety_policy` 字段（`POST /api/sessions`）或会话中间（`PATCH /api/sessions/:id/safety-policy`），或直接从确认提示升级（`B` 切换到 balanced，`A` 切换到 autonomous；`restricted` 后备永不提示，因此该模式只能通过标志/配置/API 选择）。从不选择模式的会话保持历史默认值：只读工具自动批准，其他所有内容都询问。

### 声明式安全默认值

安全模式也可以在 YAML 中声明为**默认值**，在四个范围内：

| 范围 | 位置 | 所有者 |
| ----- | -------- | ----- |
| 别名 | `~/.config/cagent/config.yaml` 中的 `aliases.<name>.safety`（或 `docker agent alias add ... --safety <mode>`） | 用户 |
| 全局设置 | `~/.config/cagent/config.yaml` 中的 `settings.safety` | 用户 |
| 每个代理 | 代理 YAML 中的 `agents.<name>.safety` | 代理作者 |
| 配置范围 | 代理 YAML 中的 `runtime.safety` | 代理作者 |

```yaml
# 代理 YAML（作者声明的默认值）
runtime:
  safety: balanced # 新会话的配置范围默认值

agents:
  root:
    safety: strict # 覆盖此代理的 runtime.safety
```

所有四个字段只接受四个规范模式 — `strict`、`balanced`、`restricted`、`autonomous`（是的，作者可以声明 `autonomous`）— 任何其他值都会以命名字段的错误失败加载。旧版拼写仍然作为 `autonomous` 的别名：`settings.YOLO`、别名 `yolo` 选项和 `--yolo` 标志。当在同一范围内都设置时，`safety` 优先于旧版 `YOLO`/`yolo`。

对于**新**根会话，按以下顺序第一个源优先：

1. 显式 `--safety` 标志
2. 显式 `--yolo` 标志
3. 别名 `safety`/`yolo` 选项
4. `settings.safety`/`settings.YOLO`（用户配置）
5. 选定代理的 `agents.<name>.safety`
6. `runtime.safety`
7. 历史默认值（只读工具自动批准，其他所有内容都询问）

**恢复会话永不重新应用默认值**：存储的模式保持不变，除非您为该运行传递显式 `--safety` 或 `--yolo` 标志。代理切换、交接和委托的子代理会话继承活动会话的模式，而不是重置它。

通过 API 创建的会话（`POST /api/sessions`）如果没有 `safety_policy`，在第一次运行开始时接收作者声明的默认值（5-6）— 加载代理配置的最早时间点。如果服务器在第一次运行之前重启，会话保持历史未设置的默认值（7）。

> [!WARNING]
> **信任：作者默认值永远不会超过您。** `runtime.safety` 和 `agents.<name>.safety` 由代理的作者编写 — 这可能是您从 URL 或 OCI 注册表拉取的配置。它们只在您没有表达偏好时填补空白：任何用户拥有的来源（CLI 标志、别名选项、用户设置）始终优先，恢复的会话保持其存储的模式。尽管如此，`autonomous` 的作者默认值意味着新会话会不经提示地运行每个工具调用 — 在运行第三方配置之前先审查它们，或使用 `settings.safety` / `--safety` 固定您自己的底线。

**自定义规则始终优先于模式**，但有一个不对称：在代理的 YAML（或全局配置）中编写的 `ask:` 规则是代理作者的建议，让位于用户选择的 `balanced`/`restricted`/`autonomous` 模式（在 `restricted` 下它们解析为模式的允许或拒绝判决，而不是引入提示），而在会话级别授予的 `ask:` 规则（交互式"始终询问"决定、会话权限 API）始终提示。

## 权限级别

权限可以在两个级别定义：

| 级别 | 位置 | 范围 |
| ----- | -------- | ----- |
| **代理级别** | 代理 YAML 配置（`permissions:` 部分） | 适用于该特定代理配置 |
| **全局（用户级别）** | `~/.config/cagent/config.yaml` 中的 `settings.permissions` | 适用于您运行的每个代理 |

钩子遵循相同的用户配置模式：代理级别钩子位于 `agents.<name>.hooks` 下，全局钩子位于 `settings.hooks` 下。参见[钩子](/ai/docker-agent/configuration/hooks/#global-user-level-hooks)。

两个级别使用相同的 `allow`/`ask`/`deny` 模式语法。当两者都存在时，它们在启动时**合并** — 来自两个来源的模式组合成单个检查器。有关详细信息，请参见[合并行为](#合并行为)。

## 代理级别配置

```yaml
agents:
  root:
    model: openai/gpt-4o
    description: 带有权限控制的代理
    instruction: 你是一个有帮助的助手。

permissions:
  # 自动批准这些工具（无需确认）
  allow:
    - "read_file"
    - "read_*" # 通配符模式
    - "shell:cmd=ls*" # 带参数匹配

  # 当没有拒绝或允许模式匹配时询问（受安全模式约束）
  ask:
    - "shell:cmd=git push*"
    - "write_file:path=/home/user/important/*"

  # 完全阻止这些工具
  deny:
    - "shell:cmd=sudo*"
    - "shell:cmd=rm*-rf*"
    - "dangerous_tool"
```

三个列表按顺序 `deny` → `allow` → `ask` 评估。`ask:` 条目不会覆盖匹配的允许规则；在需要确认的地方缩小或移除允许规则。团队级别的询问也让位于上述活动安全模式。

## 全局权限

全局权限允许您在**所有**代理上执行规则，无论您运行哪个代理配置。在您的用户配置文件中定义它们：

```yaml
# ~/.config/cagent/config.yaml
settings:
  permissions:
    deny:
      - "shell:cmd=sudo*"
      - "shell:cmd=rm*-rf*"
    allow:
      - "read_*"
      - "shell:cmd=ls*"
      - "shell:cmd=cat*"
```

这对于设置随处适用的个人安全护栏很有用 — 例如，始终阻止 `sudo` 或始终自动批准只读工具 — 而无需依赖每个代理配置包含这些规则。

### 合并行为

当全局和代理级别权限都存在时，它们在评估前合并成单一的模式集。合并工作如下：

- **来自任一来源的拒绝模式阻止工具。** 全局拒绝不能被代理级别允许覆盖，反之亦然。
- **来自任一来源的允许模式自动批准工具**（只要没有拒绝模式匹配）。
- **来自任一来源的询问模式仅在没有拒绝或允许模式匹配时考虑。** 它们在严格或旧版模式下提示，但在活动模式为 `balanced`、`restricted` 或 `autonomous` 时让位。

合并后评估顺序保持不变：**拒绝 > 允许 > 询问 > 安全模式后备**。

> [!TIP]
> **示例：全局拒绝 + 代理允许**
>
> 如果您的全局配置拒绝 `shell:cmd=sudo*` 而代理配置允许 `shell:cmd=sudo apt update`，拒绝优先。拒绝模式始终优先，无论来源。

## 模式语法

权限支持带有可选参数匹配的通配符样式模式：

### 简单模式

| 模式 | 匹配 |
| -------------- | ------------------------------ |
| `shell` | `shell` 工具的精确匹配 |
| `read_*` | 以 `read_` 开头的任何工具 |
| `github_*` | 任何 GitHub MCP 工具 |
| `*` | 所有工具 |

### 参数匹配

您可以使用 `tool:arg=pattern` 语法根据参数值匹配工具：

```yaml
permissions:
  allow:
    # 仅当 cmd 以 "ls" 或 "cat" 开头时允许 shell
    - "shell:cmd=ls*"
    - "shell:cmd=cat*"

    # 仅在特定目录中允许 edit_file
    - "edit_file:path=/home/user/safe/*"

  deny:
    # 阻止带 sudo 的 shell
    - "shell:cmd=sudo*"

    # 阻止写入系统目录
    - "write_file:path=/etc/*"
    - "write_file:path=/usr/*"
```

> [!NOTE]
> **参数值内的冒号被保留。** 只有参数条件之间的 `:key=` 令牌边界分割模式 — 出现在值内的冒号被视为普通字符，不会开始新条件。在编写参数匹配模式之前，检查工具的实际参数名称（以及它们接受字符串还是列表）。

### 多个参数条件

用冒号链接多个参数条件。所有条件必须匹配：

```yaml
permissions:
  allow:
    # 允许在当前目录中使用 ls 的 shell
    - "shell:cmd=ls*:cwd=."

  deny:
    # 阻止任何地方带 rm -rf 的 shell
    - "shell:cmd=rm*:cmd=*-rf*"
```

## 通配符模式规则

模式遵循 filepath.Match 语义，并带有一些扩展：

- `*` — 匹配任何字符序列（包括空格）
- `?` — 匹配任何单个字符
- `[abc]` — 匹配集合中的任何字符
- `[a-z]` — 匹配范围内的任何字符

匹配**不区分大小写**。

> [!TIP]
> **尾随通配符**
>
> 像 `sudo*` 这样的尾随通配符匹配任何字符包括空格，所以 `sudo*` 匹配 `sudo rm -rf /`。

## 决定类型

| 决定 | 行为 |
| --------- | --------------------------------------------------- |
| **Allow** | 工具立即执行，无需用户确认 |
| **Ask** | 用户必须在工具执行前确认（默认） |
| **Deny** | 工具被阻止并向代理返回错误 |

## 示例

### 只读代理

允许所有读取操作，阻止所有写入：

```yaml
permissions:
  allow:
    - "read_file"
    - "read_multiple_files"
    - "list_directory"
    - "directory_tree"
    - "search_files_content"
  deny:
    - "write_file"
    - "edit_file"
    - "shell"
```

### 安全 Shell 代理

允许特定安全命令，阻止危险命令：

```yaml
permissions:
  allow:
    - "shell:cmd=ls*"
    - "shell:cmd=cat*"
    - "shell:cmd=grep*"
    - "shell:cmd=find*"
    - "shell:cmd=head*"
    - "shell:cmd=tail*"
    - "shell:cmd=wc*"
  deny:
    - "shell:cmd=sudo*"
    - "shell:cmd=rm*"
    - "shell:cmd=mv*"
    - "shell:cmd=chmod*"
    - "shell:cmd=chown*"
```

### MCP 工具权限

通过限定名称控制 MCP 工具：

```yaml
permissions:
  allow:
    # 允许所有 GitHub 读取操作
    - "github_get_*"
    - "github_list_*"
    - "github_search_*"
  deny:
    # 阻止破坏性 GitHub 操作
    - "github_delete_*"
    - "github_close_*"
```

## 与钩子结合

权限与[钩子](/ai/docker-agent/configuration/hooks/)一起工作。评估顺序是：

1. 运行 **`tool_input_transform` 钩子** — 在分类、守卫或权限检查之前修补参数
2. 运行 **`tool_guard` 钩子** — 强制检查；拒绝是终止性的，询问需要新的确认（除非策略拒绝调用）
3. 运行 **`preempt_yolo` pre_tool_use 钩子** — 旧版强制检查，带有其现有的会话授权例外
4. 检查 **deny** 模式 — 如果匹配，工具被阻止
5. 检查 **allow** 模式 — 如果匹配，工具被自动批准
6. 检查 **ask** 模式 — 如果匹配，直接提示用户，跳过默认的 `pre_tool_use` 通道
7. 如果没有规则匹配，将**[安全模式](#安全模式)**应用于调用的安全标签 — 可能自动批准（或在 `restricted` 下拒绝）
8. 在模式"询问"时，运行 **pre_tool_use 钩子** — 钩子可以允许、拒绝或询问
9. 如果没有决定，**询问用户**确认

默认通道钩子只看到模式路由到"询问"的调用；它们不能覆盖拒绝决定或显式 `ask:` 规则。如果它们重写参数，强制检查和权限规则在执行前再次评估。此重新检查期间的新询问需要新的确认；早期授权不能绕过它。参见[工具阶段](/ai/docker-agent/configuration/hooks/#tool-phases-transform-guard-approve)。

> [!WARNING]
> **安全说明**
>
> 权限在客户端执行。它们有助于防止意外操作，但不应被视为不受信任代理的安全边界。对于更强的隔离，请使用[沙箱模式](/ai/docker-agent/configuration/sandbox/)。
