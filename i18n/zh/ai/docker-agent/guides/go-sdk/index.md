---
title: Go SDK
description: 将 Docker Agent 作为 Go 库使用，在您的应用程序中嵌入 AI Agent。
---

# Go SDK

_将 Docker Agent 作为 Go 库使用，在您的应用程序中嵌入 AI Agent。_

## 概述

Docker Agent 可以作为 Go 库使用，允许您直接在 Go 应用程序中构建 AI Agent。这使您可以完全以编程方式控制 Agent 的创建、工具集成和执行。

> [!NOTE]
> **导入路径**
>
> ```go
> import "github.com/docker/docker-agent/pkg/..."
> ```

## 核心包

| 包                | 用途                                  |
| ---------------------- | ---------------------------------------- |
| `pkg/agent`            | Agent 创建和配置         |
| `pkg/runtime`          | Agent 执行和事件流      |
| `pkg/session`          | 对话状态管理            |
| `pkg/team`             | 多 Agent 团队组合             |
| `pkg/tools`            | 工具接口和工具             |
| `pkg/tools/builtin`    | 内置工具（shell、filesystem 等） |
| `pkg/model/provider/*` | 模型提供商客户端                   |
| `pkg/config/latest`    | 配置类型                      |
| `pkg/environment`      | 环境和密钥                  |
| `pkg/embeddedchat`     | 用于在自定义 UI 中嵌入 Agent 运行时的无界面聊天会话 |
| `pkg/tui/components/toolconfirm` | 工具确认策略：`Decision` 枚举、`BuildPermissionPattern`、键绑定和拒绝原因预设。共享此包而不是复制权限模式逻辑。 |
| `pkg/tui/service`      | `StaticSessionState` — 一个具有保守固定值的 `SessionStateReader`，用于在完整 TUI 应用程序之外渲染消息/工具视图。替换手写的九方法存根。 |
| `pkg/tui/animation`    | `Stopper` / `StopView` — 动画生命周期契约。在从 UI 中移除的视图上调用 `StopAnimation` 以防止泄漏的 tick 订阅。 |
| `pkg/tui/components/transcript` | 嵌入式成绩单视图，带有只读 `Messages()` 访问器，用于在主机测试和持久化层中观察对话结构。 |

## 嵌入 TUI 组件

在 Docker Agent 的 TUI 原语之上构建自定义 UI 时，四个包定义了保持运行时和 UI 同步的契约：

- **`pkg/tui/components/toolconfirm`** — 导入此包以获取权限决策策略，而不是复制模式构建逻辑。`Decision` 枚举、`BuildPermissionPattern` 辅助函数和拒绝原因预设是规范的真实来源：确认对话框中向用户显示的任何模式正是授予运行时的模式。
- **`pkg/tui/service`** — 在完整 TUI 应用程序之外渲染单个消息或工具视图时，使用 `StaticSessionState` 作为存根 `SessionStateReader`。它为所有九个接口方法返回保守的固定值，消除了手写存根的需要。
- **`pkg/tui/animation`** — 在拥有基于 tick 动画的任何视图上实现 `animation.Stopper`。每当从 UI 层次结构中移除视图时调用 `StopAnimation`，以防止泄漏的 `time.Tick` 订阅针对死视图触发。
- **`pkg/tui/components/transcript`** — 嵌入成绩单视图以显示对话历史。使用 `Messages()` 方法读取当前的成绩单消息切片（视为只读——变更会导致渲染不同步）。这对于断言聊天历史的主机端测试，以及需要快照对话状态的持久化层很有用。

### 轻依赖编辑器、对话框和工具渲染

- 使用 `pkg/tui/commands` 进行命令项和斜杠解析，使用 `components/editor/completions.NewCommandCompletion` 进行补全。应用程序构建器移至 `pkg/tui/commands/defaults.BuildCommandCategories`；嵌入者应提供自己的类别。参数提供者保持惰性。
- 使用 `pkg/tui/dialog/common` 进行对话框接口、打开/关闭消息和多选结果。使用 `pkg/tui/dialog/toolconfirmation` 进行确认、拒绝和 `RuntimeResumeMsg`。父 `dialog` 包保留面向应用程序的兼容性包装器，但导入应用程序对话框。
- `components/messages`、`components/transcript` 和 `components/reasoningblock` 默认为通用/API 工具视图。使用它们的 `WithToolRenderers` 选项提供实例注册表。对于丰富的内置视图，显式导入 `pkg/tui/components/tool/defaults` 并使用 `defaults.NewRegistry()` 代替。

```go
registry := tool.NewRegistry() // 通用回退、fetch 和 category:api
registry.Register("my_tool", myRenderer)
list := messages.New(ar, state, messages.WithToolRenderers(registry))
confirmation := toolconfirmation.NewToolConfirmationDialog(
    ar, event, state, messages.WithToolRenderers(registry),
)
```

`Registry.Register` 替换进程全局的 `tool.Register`。解析顺序为精确名称，然后是 `category:<name>`，然后是通用回退；自定义渲染器在每个层级都优先于其内置对应项。`tui.WithToolRenderers` 仍然接受构建器映射，现在作用域到该 TUI。Docker Agent 的正常 TUI 显式使用所有内置渲染器，包括在推理块和确认中。共享的工具名称、连线参数和结果元数据位于 `pkg/tools/builtin/<tool>/types`；导入它们不会导入执行。

对于 Gordon 风格的主机，用 `common` 和 `toolconfirmation` 替换父 `dialog` 导入，保持现有的消息适配器和会话生命周期。保持关闭/打开/结果命令按顺序：取消拒绝选择器必须返回到确认而不恢复执行。批准模式状态更改仍然在 `Update` 期间同步发生。继续在主机生命周期的同一点调用 `Init` 并执行其返回的命令。使用带有共享缓存渲染器的 `transcript.Rebuild` 的主机可以在主题更改时在重建之前调用 `registry.InvalidateCaches()`；注册表隔离适用于注册，而不是渲染器自己的缓存。

这些入口点排除了应用程序、CLI、MCP 工具集实现和 JavaScript 引擎。运行时事件类型仍保留 MCP 协议支持和运行时自己的内置工具；这不是运行时或远程会话重构。

## 显式加载器默认值

`pkg/teamloader/defaults.LoaderOpts()` 提供完整的提供商、工具集和源注册表，而不注册运行时工厂。使用 `runtime.WithHarnessFactory(codingharness.Factory)` 和 `runtime.WithCommandEvaluatorFactory(jscommands.Factory)` 在每个运行时上启用可选的执行功能。

现有的 `loaderdefaults.Opts()` 仍然是兼容性辅助函数：它返回这些加载器选项，并全局注册 harness 和 JavaScript 工厂。两个辅助函数都链接完整默认值；轻依赖嵌入者应继续提供自己的注册表。

## 加载的配置到运行时

`pkg/bootstrap.RuntimeOpts(loaded, runConfig)` 将 `teamloader.LoadResult` 转换为模型切换和预算选项。它重用加载期间解析的共享模型目录和加密配置。它不加载团队、创建会话、注册工厂或拥有资源。

```go
opts := bootstrap.RuntimeOpts(loaded, runConfig)
opts = append(opts,
    runtime.WithSessionStore(store),
    runtime.WithCurrentAgent(agentName),
    runtime.WithWorkingDir(workingDir),
    runtime.WithHarnessFactory(codingharness.Factory),
    runtime.WithCommandEvaluatorFactory(jscommands.Factory),
)
rt, err := runtime.New(ctx, loaded.Team, opts...)
```

环境和目录初始化在调用 `RuntimeOpts` 时发生。目录初始化失败保留运行时的惰性回退。后续选项可以覆盖组装默认值；调用者仍然选择交互策略、跟踪、存储和清理。特别是，调用者拥有提供的会话存储，共享团队的工具集必须比其所有运行时活得更久。

CLI 对其初始运行时和 TUI 生成的运行时都使用此辅助函数。HTTP API 将相同的清单预算连接到其原生运行时；其他服务适配器保留其现有的连接和预算行为。

## 执行能力检查

`(*runtime.LocalRuntime).AgentExecutionCapabilities(name)` 返回静态原生/harness 配置文件，而不启动工具、构建驱动程序或初始化预算计数器。未知的 Agent 返回 nil。相同的可选配置文件可在 `runtime.AgentConfigInfo`、`team_info` 中的 `runtime.AgentDetails` 以及本地启动/刷新 `runtime.AgentInfoEvent` 值中获得。请参阅[执行能力](/ai/docker-agent/features/api-server/#execution-capabilities)了解字段含义和未知/远程行为。

`runtime.Runtime` 和现有函数签名保持不变。导出的检查/事件结构有新的可选字段：使用这些结构的**无键**复合字面量的下游代码必须切换到有键字面量。现有的有键字面量和接受额外字段的 JSON 消费者保持兼容。能力支持不能证明适配器安装了配置或策略需要批准。

## 无界面嵌入式聊天 (`pkg/embeddedchat`)

`pkg/embeddedchat` 是 Docker Agent 运行时的轻量包装器，让您可以从自己的 UI 驱动 Agent，而不是运行 Docker Agent 的 Bubble Tea 应用程序。它处理运行时构建、事件投影和对话状态，暴露简单的 `Send` / `Confirm` / `Restart` / `Close` API。

### 创建会话

```go
import (
    "context"
    "fmt"
    "strings"

    dagentcfg "github.com/docker/docker-agent/pkg/config"
    dagentruntime "github.com/docker/docker-agent/pkg/runtime"
    "github.com/docker/docker-agent/pkg/embeddedchat"
    "github.com/docker/docker-agent/pkg/embeddedchat/defaults"
)

chat, err := embeddedchat.New(ctx, embeddedchat.Config{
    // AgentSource 可以是文件路径、原始 YAML 字节或 OCI 引用。
    AgentSource: dagentcfg.NewBytesSource("agent", []byte(agentYAML)),
    LoadOpts: defaults.Opts(),
})
if err != nil {
    return err
}
defer chat.Close()
```

### 发送消息并读取事件

`Send` 将用户消息附加到对话并返回 `Event` 值的通道。排空通道直到它关闭。

```go
events, err := chat.Send(ctx, "Hello! What can you do?")
if err != nil {
    return err
}

var response strings.Builder
for ev := range events {
    switch {
    case ev.Text != "":
        response.WriteString(ev.Text)
    case ev.Tool != nil && ev.Tool.NeedsConfirmation:
        // 批准待处理的工具调用（使用 ResumeApproveSession 允许所有）。
        if err := chat.Confirm(ctx, dagentruntime.ResumeApprove()); err != nil {
            return err
        }
    case ev.Tool != nil && ev.Tool.Finished:
        fmt.Printf("[tool %s finished]\n", ev.Tool.Def.Name)
    case ev.Err != nil:
        fmt.Printf("error: %v\n", ev.Err)
    case ev.Done:
        fmt.Println("\n[turn complete]")
    }
}
fmt.Print(response.String())
```

### 重启对话

在不重新创建运行时的情况下开始新对话：

```go
if err := chat.Restart(); err != nil {
    return err
}
```

### 事件类型

| 字段          | 何时设置                                                                 |
| -------------- | ------------------------------------------------------------------------ |
| `Text`         | 助手文本增量；累积成字符串以获取完整回复。       |
| `Tool`         | 工具调用已启动、需要确认或已完成。                    |
| `Tool.NeedsConfirmation` | 运行时被阻塞，直到调用 `Confirm`。              |
| `Tool.Finished` | 工具调用完成；如果出错则 `Tool.IsError` 为 true。             |
| `Err`          | 面向用户的运行时错误；不会再有内容事件。           |
| `Done`         | 轮次干净结束；没有更多事件。                                       |
| `Elicitation`  | 待处理的 MCP 引出请求（仅 `Config.ForwardElicitation`）；用 `RespondToElicitation` 回答。 |
| `RuntimeEvent` | 对于需要完整流的调用者的原始 `runtime.Event`。      |

### 选择性行为

默认值适合普通聊天 UI；更丰富的主机（JS 桥接、浏览器构建）可以选择更多：

```go
chat, err := embeddedchat.New(ctx, embeddedchat.Config{
    Team: myTeam,
    // 不将进程工作目录记录为工作区来源
    // （wasm 主机、服务器）。对话仅在 SessionOptions 设置时才获取 WorkingDir。
    NonLocal: true,
    // 显示 MCP 引出请求而不是拒绝它们。
    ForwardElicitation: true,
    // 还传递紧凑投影丢弃的事件（推理、交接、
    // 模型回退、token 使用等），仅设置 RuntimeEvent。
    ForwardAllEvents: true,
})
```

使用 `ForwardElicitation`，运行时保持阻塞直到您回答；一旦运行出错或被取消，请求会自动为您拒绝：

```go
case ev.Elicitation != nil:
    err := chat.RespondToElicitation(ctx, tools.ElicitationActionAccept,
        map[string]any{"token": token}, ev.Elicitation.ElicitationID)
```

对于超出此范围的任何内容，调用 `chat.Runtime()` 直接访问底层的 `runtime.Runtime`。

> [!WARNING]
> **破坏性更改：`Runtime.ResumeElicitation` (#3584)**
>
> `Runtime.ResumeElicitation` 增加了 `elicitationID` 参数，以便响应可以与特定的并发引出请求相关联（一旦多个后台作业可以同时引出输入就需要）。它被声明为**可变参数**（`elicitationID ...string`），特别是为了让现有的 3 参数形式的*调用者*保持编译不变——`rt.ResumeElicitation(ctx, action, content)` 仍然有效并回退到解析唯一的待处理请求。
>
> 如果您实现自己的 `runtime.Runtime`（而不是嵌入 `runtime.LocalRuntime`/`runtime.RemoteRuntime`），您确实需要更新方法的签名以匹配，并添加一个 `OnElicitationRequest(handler func(runtime.Event))` 方法（如果您的运行时从不引发引出，则 no-op 也可以）——两者都是必需的接口方法，匹配 `OnToolsChanged`/`OnBackgroundEvent` 已使用的现有 no-op-able 模式。

### 直接运行时引出处理程序

`runtime.WithElicitationHandler(tools.ElicitationHandler)` 在本地运行时安装同步的请求上下文感知处理程序。使用此选项，请求直接处理，而不是也发出引出事件或等待 `ResumeElicitation`。处理程序必须遵守取消并在返回之前验证响应。后台请求保留自己的操作生命周期。`WithNonInteractive(true)` 仍然优先，拒绝请求而不调用处理程序。没有此选项的运行时保持现有的事件/等待者行为。

## RAG 工具集（选择退出）

RAG 工具集（`type: rag`）包含在 `NewDefaultToolsetRegistry()`（来自 `pkg/teamloader/toolsets`）和 `loaderdefaults.Opts()`（来自 `pkg/teamloader/defaults`，使用约定的导入别名 `loaderdefaults`）中。

底层的 tree-sitter 代码解析器使用 cgo，但 `pkg/rag/treesitter` 中的构建标签保护意味着无论 `CGO_ENABLED` 如何，导入该包都是安全的：使用 `CGO_ENABLED=0` 时，解析器存根编译进来，并在首次使用时返回运行时错误，而不是在编译时失败。

要在运行时禁用 RAG 工具集——在加载时显示警告而不是来自 `!cgo` 存根的延迟错误——在将其传递给 `teamloader.Load` 之前从注册表中删除它。这不会删除其包依赖项；使用手选注册表而不导入完整默认值来实现：

```go
import (
    "github.com/docker/docker-agent/pkg/teamloader"
    loadertoolsets "github.com/docker/docker-agent/pkg/teamloader/toolsets"
)

// 选择退出 RAG 工具集；声明 type: rag 的配置会向 Agent
// 附加加载时警告，而不是在文档处理时失败。
creators := loadertoolsets.DefaultToolsetCreators()
delete(creators, "rag")
registry := teamloader.NewToolsetRegistry(creators)
```

在调用 `teamloader.Load` 时通过 `teamloader.WithToolsetRegistry(registry)` 传递自定义注册表。请注意，除非设置了 `teamloader.WithStrict`，否则 `teamloader.Load()` 不会为未知的工具集类型返回错误——失败被记录为加载时警告，可以通过 `agent.DrainWarnings()` 检索；它也会通过日志记录和 TUI 通知显示。

### 内存文档上的 RAG

没有文件系统的主机（浏览器、在内存中保存上传的服务器）可以直接将文档交给 `pkg/rag`。设置 `ManagersBuildConfig.Documents`，一个以逻辑路径为键的 `rag.Documents` 映射，管理器会索引这些而不是读取文件：RAG 的 `docs` 在路径中选择（精确路径、目录前缀或 glob），每个策略通过其正常管道（`bm25`、`chunked-embeddings`、`semantic-embeddings`、fusion、reranking）索引选择，`return_full_content` 读取提供的文档，更改检查和文件监视器变为 no-op。选择无文档的 `docs` 条目会使 `NewManager` 失败；nil `Documents` 保持文件系统行为。

```go
mgr, err := rag.NewManager(ctx, "handbook", ragCfg, rag.ManagersBuildConfig{
    ParentDir:     "/",
    Env:           runConfig.EnvProvider(),
    RuntimeConfig: runConfig,
    Documents:     rag.Documents{"handbook/leave.md": leave, "handbook/expenses.md": expenses},
})
if err != nil {
    return err
}
ts := ragtool.New(mgr, mgr.ToolName(), ragtool.WithIndexingTimeout(ragCfg.GetIndexingTimeout()))
```

`cmd/wasm/toolsets.go` 将此注册为浏览器的 `type: rag` 创建器，由 `createSession` 的 `documents` 选项提供。

## 使用手选注册表加载 YAML（精简嵌入）

`loaderdefaults.Opts()` 链接每个提供商 SDK、每个内置工具集和每个 Agent 源类型。当您嵌入 docker-agent 并从 YAML（二进制文件中发送的文件或 OCI 工件）加载 Agent 时，您可以声明您的二进制文件支持的确切内容，并让 docker-agent 在构建任何模型或工具集**之前**拒绝其他任何内容：

```go
import (
    "github.com/docker/docker-agent/pkg/config"
    "github.com/docker/docker-agent/pkg/config/ocisource"
    "github.com/docker/docker-agent/pkg/model/provider"
    "github.com/docker/docker-agent/pkg/model/provider/anthropic"
    "github.com/docker/docker-agent/pkg/teamloader"
    "github.com/docker/docker-agent/pkg/tools/builtin/api/client"
    "github.com/docker/docker-agent/pkg/tools/builtin/think"
)

team, err := teamloader.Load(ctx, ocisource.New("myorg/agent:v1"), runConfig,
    teamloader.WithProviderRegistry(provider.NewRegistry(map[string]provider.Factory{
        "anthropic": provider.Adapt(anthropic.NewClient),
    })),
    teamloader.WithToolsetRegistry(teamloader.NewToolsetRegistry(map[string]teamloader.ToolsetCreator{
        "api":   client.Creator(teamloader.NewEnvExpander),
        "think": teamloader.Creator(think.CreateToolSet),
    })),
    // 拒绝每个可选功能；传递例如 config.FeatureSkills 来允许一个。
    teamloader.WithStrict(),
)
```

- **提供商**：每个提供商包的 `NewClient` 通过 `provider.Adapt` 变成 `provider.Factory`。提供商在注册表解析它们的类型上匹配——自定义 `providers:` 条目或别名如 `mistral` 算作 `openai`。如果您喜欢复制和修剪，`providers.DefaultFactories()`（来自 `pkg/model/provider/providers`）是完整表。
- **工具集**：构造函数需要运行时配置的内置工具集包（加上 `pkg/tools/mcp` 和 `pkg/tools/a2a`）导出匹配 `teamloader.ToolsetCreator` 的 `Creator`；无配置的（`think`、`todo`、`plan`...）用 `teamloader.Creator(think.CreateToolSet)` 或 `teamloader.CreatorFromToolset(todo.CreateToolSet)` 包装，这使这些包不受 `pkg/config` 影响，因此它们仍然可以交叉编译到 wasm/plan9。`toolsets.DefaultToolsetCreators()`（来自 `pkg/teamloader/toolsets`）是完整表。
- **Agent 源**：`config.NewFileSource` / `config.NewBytesSource` / `config.NewURLSource` 位于 `pkg/config`；OCI 源位于 `pkg/config/ocisource` 中的 `ocisource.New`；HCL 支持是源装饰器，`pkg/config/hcl` 中的 `hcl.NewSource(inner)`。`pkg/config/sources` 解析任何引用（文件、目录、URL、OCI、用户别名、内置 Agent），代价是链接所有这些。引用外部 Agent（`sub_agents: [myorg/reviewer]`）的子 Agent 需要包装 `sources.Resolve` 的 `teamloader.WithSourceResolver`（如 `loaderdefaults.Opts()` 所做）——或您自己的解析器。
- **可选加载器功能**：加载器过去无条件链接的所有内容现在都是选项，因此 `pkg/teamloader` 在 `pkg/runtime` 之上不添加模块。启用您的配置使用的：`teamloader.WithExpander(js.NewJsExpander)` 用于指令/命令中的 `${...}` JavaScript（默认仅解析 `${env.NAME}`；还要为斜杠命令调用 `jscommands.Register()`），`teamloader.WithCodeMode(codemode.Wrap)` 用于 `code_mode_tools`，`teamloader.WithToon(toon.Wrap)` 用于 `toon` 字段，`teamloader.WithDeferredTools(deferred.New)` 用于 `defer`，以及 `runtime.RegisterHarness(codingharness.Factory)` 用于 `harness:` Agent。使用您未启用的功能的配置会加载失败，错误消息命名该选项。
- **严格模式**：`teamloader.WithStrict(features...)` 以 `*config.UnsupportedError` 失败加载，列出您未启用的**每个**配置依赖的提供商类型、工具集类型和可选功能，以及需要它们的配置位置。可选功能是 `config.FeatureHooks`、`config.FeatureHarness`、`config.FeatureAgentRouting`、`config.FeatureSkills`、`config.FeatureExternalAgents`、`config.FeatureCodeMode`、`config.FeatureToon` 和 `config.FeatureDeferredTools`；除非列出，否则不启用。`auto` 模型上的 Agent 被急切解析，因此它们落在的提供商也会被检查。没有 `WithStrict`，未知的工具集类型保持加载时警告，未知的提供商在构建其模型时失败。

`config.Requires(cfg)` 为您自己的检查暴露相同的审计。`pkg/embeddedchat` 通过 `Config.LoadOpts` 接受所有这些。完整示例位于 [examples/golibrary/yamlstrict](https://github.com/docker/docker-agent/tree/main/examples/golibrary/yamlstrict)。

> [!WARNING]
> **破坏性更改：Agent 源移出 `pkg/config`**
>
> `config.Resolve`、`config.ResolveSources`、`config.ResolveAlias` 和 `config.BuiltinAgentNames` 现在在 `pkg/config/sources` 中；`config.NewOCISource` 是 `pkg/config/ocisource` 中的 `ocisource.New`；并且 `config.Load` 不再自动检测 HCL——用 `hcl.NewSource` 包装源（`sources.Resolve` 为您做这件事）。`teamloader.ToolsetRegistry` 获得了 `Has(toolsetType string) bool` 方法。
>
> 如果您在没有 `loaderdefaults.Opts()` 的情况下调用 `teamloader.Load`，JavaScript 扩展、代码模式、TOON、延迟工具和 harness Agent 现在关闭，直到您启用它们（请参阅上面的*可选加载器功能*）。使用 `harness:` Agent 的代码构建团队必须调用 `runtime.RegisterHarness(codingharness.Factory)`；`codingharness.Label` 移入运行时。

### 每运行时功能配置

优先使用实例选项而不是 `runtime.RegisterHarness` 和 `runtime.RegisterCommandEvaluator`，它们影响整个进程：

```go
rt, err := runtime.New(ctx, team,
    runtime.WithProviderRegistry(providers),
    runtime.WithHarnessFactory(codingharness.Factory),
    runtime.WithCommandEvaluatorFactory(jscommands.Factory),
)
```

仅在需要时导入 `pkg/codingharness` 或 `pkg/runtime/jscommands`。向任一工厂选项传递 `nil` 会显式禁用该运行时的该功能，即使另一个调用者注册了全局默认值。省略选项保留旧的全局回退，包括在运行时构建后进行的注册。工厂仍然在执行时惰性调用。与 `ResolveCommand` 一起使用的运行时装饰器应转发 `CommandEvaluatorFactory() runtime.CommandEvaluatorFactory` 以保持此选择。`runtime.Runtime` 接口本身保持不变。

这些选项也可通过 `embeddedchat.Config.RuntimeOptions` 使用。加载器策略保持独立：`teamloader.WithStrict(config.FeatureHarness)` 允许 harness 声明但不安装驱动程序。同样，提供实现不会自动在严格模式下授权功能。

### 没有 JavaScript 的 HTTP 工具

`pkg/tools/builtin/api/client` 包接受扩展器而不是导入 JavaScript。用以下方式注册仅占位符的 HTTP 工具：

```go
"api": client.Creator(teamloader.NewEnvExpander),
```

这支持 `${env.NAME}` 和绑定的 `${argument}` 占位符，并在每个请求上解析凭据。未知的占位符和 JavaScript 表达式保持不变。`api.Creator` 和 `api.New` 为现有调用者保留完整的 JavaScript 和上游头行为。叶包**不会**自动扩展 `${headers.NAME}`；使用 `client.WithHeaderResolver` 提供该策略。传递 `upstream.ResolveHeaders` 恢复旧行为，但也会导入 JavaScript。

完整的仅占位符示例位于 [examples/golibrary/leanapi](https://github.com/docker/docker-agent/tree/main/examples/golibrary/leanapi)。旧的 `yamlstrict` 示例故意保留支持 JavaScript 的 API 和 fetch 工具。

选择叶包从 HTTP 工具的导入闭包中删除四个外部模块：Goja、regexp2、go-sourcemap 和 pprof。导入完整默认值然后删除注册表条目**不会**删除这些包依赖项。

Go 包依赖项和模块要求不同：这些更改减少了编译的包及其所需的源模块。Docker Agent 仍然有一个 `go.mod`，因此这不承诺同样小的 `go list -m all` 图或小的 `go mod download all`。独立版本的可选模块将是单独的打包更改。

## 注册自定义内置主题

嵌入 Docker Agent 时，您可以通过 `styles.RegisterBuiltinThemes` 贡献自己的内置主题。注册的主题与现有的主题选择器、`/theme` 命令和 `settings.theme` 配置键无缝集成——它们的行为与 Docker Agent 自己的捆绑主题完全一样。

```go
import (
    "embed"

    "github.com/docker/docker-agent/pkg/tui/styles"
)

//go:embed themes/*.yaml
var brandThemes embed.FS

// 在启动时调用，在应用任何持久化主题之前：
if err := styles.RegisterBuiltinThemes(brandThemes); err != nil {
    return err
}
```

每个主题文件位于嵌入文件系统中的 `themes/<name>.yaml`，是**部分覆盖**——只需要您想更改的颜色；其他所有内容都回退到 `DefaultTheme()`。

```yaml
# themes/brand.yaml
name: Brand
colors:
  accent: "#FF6A00"
  background: "#1A0F0A"
```

如果省略 `name:`，Docker Agent 在主题选择器中使用文件名词干作为显示名称（例如从 `themes/brand.yaml` 获取 `brand`）。

要完全替换 Docker Agent 的默认主题，将文件作为 `themes/default.yaml` 发送——它遮蔽捆绑的默认值，同时继承您未设置的任何颜色。

**语义：**

- 注册的源优先于捆绑的主题；注册的 ref 覆盖同名的捆绑主题。
- 在多个注册源中，最后注册的在冲突时获胜。
- `RegisterBuiltinThemes` 急切验证（nil fs、缺少 `themes/` 目录），因此错误在注册时显示，而不是在选择器时。

## MCP OAuth Token 持久化

默认情况下，MCP OAuth token 仅存储在内存中，不会跨进程重启持久化。CLI 在启动时自动注册密钥环支持的存储；在将 Docker Agent 作为库嵌入时，如果您希望 token 在重启后存活，必须自己这样做。

在初始化任何 MCP 工具集**之前**调用 `keyringstore.Register()` 以启用 OS 密钥环支持的 token 存储：

```go
import "github.com/docker/docker-agent/pkg/tools/mcp/keyringstore"

func main() {
    // 必须在对带有远程 MCP 工具集的配置调用 teamloader.Load() 之前调用；
    // 在存储创建后调用会 panic。
    keyringstore.Register()
    // ... 其余启动代码
}
```

> [!WARNING]
> **调用顺序很重要**
>
> 如果在默认 token 存储已惰性初始化后调用 `keyringstore.Register()`，Docker Agent 会 panic。存储在构建任何远程 MCP 工具集时初始化——这发生在 `teamloader.Load()` 内部。始终在对包含远程 MCP 工具集的配置调用 `teamloader.Load()` 之前调用 `keyringstore.Register()`。

如果您不需要持久化 OAuth token（例如，在短期批处理作业或测试中），请省略调用，token 将在进程生命周期内保存在内存中。

### 会话作用域 token 存储

进程范围的存储（密钥环支持或内存中）由进程中的每个远程 MCP 工具集共享。在一个进程中保持多个隔离会话的主机（服务器、wasm 桥接）使用 `mcp.WithOAuthTokenStore` 为一个会话的工具集提供私有存储，这样会话永远不会看到彼此的 token：

```go
import "github.com/docker/docker-agent/pkg/tools/mcp"

ctx := mcp.WithOAuthTokenStore(ctx, mcp.NewInMemoryTokenStore())
team, err := teamloader.Load(ctx, source, runConfig, opts...)
```

覆盖由 `mcp.CreateToolSet` / `mcp.Creator` 读取，因此它仅对从该上下文构建的远程 MCP 工具集生效；nil 存储（或无覆盖）回退到进程范围的默认值。将相同的上下文传递给多个 `teamloader.Load` 调用会在它们之间共享一个存储，匹配单个会话的进程范围默认行为。

## JavaScript 命令表达式（选择加入）

斜杠命令指令可以嵌入 `${...}` JavaScript 表达式（`${args[0]}`、`${args.join(" ")}`、`${tool({...})}`）。评估它们需要 goja JavaScript 引擎，该引擎故意不在 `pkg/runtime` 的导入图中，以便代码构建的嵌入者默认不链接它。

CLI、`loaderdefaults.Opts()`、`pkg/cli.Run()` 和 `embeddedchat/defaults` 自动启用它。如果您在代码中构建团队，直接调用 `runtime.ResolveCommand`（或 `cli.PrepareUserMessage`）**并且**在命令中使用 `${...}` 表达式，请自己注册评估器：

```go
import "github.com/docker/docker-agent/pkg/runtime/jscommands"

func main() {
    jscommands.Register()
    // ... 其余启动代码
}
```

没有注册，`${...}` 表达式保持未展开，并记录命名修复的警告；关于命令解析的其他一切（包括旧的 `!tool(...)` 语法）照常工作。

## 基本示例

创建一个简单的 Agent 并运行它：

```go
package main

import (
    "context"
    "fmt"
    "log"
    "os/signal"
    "syscall"

    "github.com/docker/docker-agent/pkg/agent"
    "github.com/docker/docker-agent/pkg/config/latest"
    "github.com/docker/docker-agent/pkg/environment"
    "github.com/docker/docker-agent/pkg/model/provider/openai"
    "github.com/docker/docker-agent/pkg/runtime"
    "github.com/docker/docker-agent/pkg/session"
    "github.com/docker/docker-agent/pkg/team"
)

func main() {
    ctx, cancel := signal.NotifyContext(context.Background(),
        syscall.SIGINT, syscall.SIGTERM)
    defer cancel()

    if err := run(ctx); err != nil {
        log.Fatal(err)
    }
}

func run(ctx context.Context) error {
    // 创建模型提供商
    llm, err := openai.NewClient(
        ctx,
        &latest.ModelConfig{
            Provider: "openai",
            Model:    "gpt-4o",
        },
        environment.NewDefaultProvider(),
    )
    if err != nil {
        return err
    }

    // 创建 Agent
    assistant := agent.New(
        "root",
        "You are a helpful assistant.",
        agent.WithModel(llm),
        agent.WithDescription("A helpful assistant"),
    )

    // 创建团队和运行时
    t := team.New(team.WithAgents(assistant))
    rt, err := runtime.New(ctx, t)
    if err != nil {
        return err
    }

    // 使用用户消息运行
    sess := session.New(
        session.WithUserMessage("What is 2 + 2?"),
    )

    messages, err := rt.Run(ctx, sess)
    if err != nil {
        return err
    }

    // 打印响应
    fmt.Println(messages[len(messages)-1].Message.Content)
    return nil
}
```

## 自定义工具

为您的 Agent 定义自定义工具：

```go
package main

import (
    "context"
    "fmt"

    "github.com/docker/docker-agent/pkg/agent"
    "github.com/docker/docker-agent/pkg/model/provider"
    "github.com/docker/docker-agent/pkg/tools"
)

// 定义工具的输入 schema
type AddNumbersArgs struct {
    A int `json:"a"`
    B int `json:"b"`
}

// 实现工具处理程序
func addNumbers(ctx context.Context, toolCall tools.ToolCall, _ tools.Runtime) (*tools.ToolCallResult, error) {
    var args AddNumbersArgs
    // 使用 tools.UnmarshalToolArguments 而不是直接使用 encoding/json，
    // 以便 aijson 修复（和修复遥测）应用于工具调用参数。
    if err := tools.UnmarshalToolArguments(ctx, toolCall, &args); err != nil {
        return nil, err
    }

    result := args.A + args.B
    return tools.ResultSuccess(fmt.Sprintf("%d", result)), nil
}

func createCalculator(llm provider.Provider) *agent.Agent {
    // 创建工具定义
    addTool := tools.Tool{
        Name:        "add",
        Category:    "math",
        Description: "Add two numbers together",
        Parameters:  tools.MustSchemaFor[AddNumbersArgs](),
        Handler:     addNumbers,
    }

    // 与 Agent 一起使用
    return agent.New(
        "root",
        "You are a calculator. Use the add tool for arithmetic.",
        agent.WithModel(llm),
        agent.WithTools(addTool),
    )
}
```

## 流式响应

在事件发生时处理它们：

```go
func runStreaming(ctx context.Context, rt runtime.Runtime, sess *session.Session) error {
    events := rt.RunStream(ctx, sess)

    for event := range events {
        switch e := event.(type) {
        case *runtime.StreamStartedEvent:
            fmt.Println("Stream started")

        case *runtime.AgentChoiceEvent:
            // 在响应块到达时打印它们
            fmt.Print(e.Content)

        case *runtime.ToolCallEvent:
            fmt.Printf("\n[Tool call: %s]\n", e.ToolCall.Function.Name)

        case *runtime.ToolCallConfirmationEvent:
            // 自动批准工具调用
            rt.Resume(ctx, runtime.ResumeRequest{
                Type: runtime.ResumeTypeApproveSession,
            })

        case *runtime.ToolCallResponseEvent:
            fmt.Printf("[Tool response: %s]\n", e.Response)

        case *runtime.StreamStoppedEvent:
            fmt.Println("\nStream stopped")

        case *runtime.ErrorEvent:
            return fmt.Errorf("error: %s", e.Error)
        }
    }

    return nil
}
```

## 多 Agent 团队

创建委托给子 Agent 的 Agent：

```go
package main

import (
    "github.com/docker/docker-agent/pkg/agent"
    "github.com/docker/docker-agent/pkg/model/provider"
    "github.com/docker/docker-agent/pkg/team"
    "github.com/docker/docker-agent/pkg/tools/builtin/transfertask"
)

func createTeam(llm provider.Provider) *team.Team {
    // 创建子 Agent
    researcher := agent.New(
        "researcher",
        "You research topics thoroughly.",
        agent.WithModel(llm),
        agent.WithDescription("Research specialist"),
    )

    // 创建带有子 Agent 的根 Agent
    coordinator := agent.New(
        "root",
        "You coordinate research tasks.",
        agent.WithModel(llm),
        agent.WithDescription("Team coordinator"),
        agent.WithSubAgents(researcher),
        agent.WithToolSets(transfertask.New()),
    )

    return team.New(team.WithAgents(coordinator, researcher))
}
```

## 内置工具

使用 Docker Agent 的内置工具：

```go
import (
    "os"

    "github.com/docker/docker-agent/pkg/agent"
    "github.com/docker/docker-agent/pkg/config"
    "github.com/docker/docker-agent/pkg/model/provider"
    "github.com/docker/docker-agent/pkg/tools/builtin/filesystem"
    "github.com/docker/docker-agent/pkg/tools/builtin/shell"
    "github.com/docker/docker-agent/pkg/tools/builtin/think"
    "github.com/docker/docker-agent/pkg/tools/builtin/todo"
)

func createAgentWithBuiltinTools(llm provider.Provider) *agent.Agent {
    // 需要它的工具的运行时配置
    rtConfig := &config.RuntimeConfig{
        Config: config.Config{
            WorkingDir: "/path/to/workdir",
        },
    }

    return agent.New(
        "root",
        "You are a developer assistant.",
        agent.WithModel(llm),
        agent.WithToolSets(
            // 用于运行命令的 Shell 工具
            shell.New(os.Environ(), rtConfig),
            // 文件系统工具
            filesystem.New(rtConfig.Config.WorkingDir),
            // 用于推理的 Think 工具
            think.New(),
            // 用于任务跟踪的 Todo 工具
            todo.New(),
        ),
    )
}
```

## HTTP 中间件 / Transport 包装器

使用 `options.WithHTTPTransportWrapper` 将 HTTP 中间件注入 Docker Agent 构建的所有提供商客户端的 transport 链中。这对于请求跟踪、注入自定义头、收集指标或 HTTP 层的任何其他横切关注点很有用。

```go
import (
    "net/http"

    "github.com/docker/docker-agent/pkg/model/provider/options"
)

type headerTransport struct {
    base http.RoundTripper
}

func (t *headerTransport) RoundTrip(req *http.Request) (*http.Response, error) {
    req = req.Clone(req.Context())
    req.Header.Set("X-Request-Source", "my-app")
    return t.base.RoundTrip(req)
}

// 示例：向每个出站 LLM 请求添加自定义头
wrapper := options.WithHTTPTransportWrapper(
    func(base http.RoundTripper) http.RoundTripper {
        return &headerTransport{base: base}
    },
)

client, err := openai.NewClient(ctx, &latest.ModelConfig{
    Provider: "openai",
    Model:    "gpt-4o",
}, env, wrapper)
```

包装器接收已检测的 transport（OpenTelemetry、SSE 解压、Desktop 代理支持）作为其 `base` 参数，因此包装它保留所有内置行为。

**支持的提供商：** Anthropic、OpenAI、Gemini（GeminiAPI 后端）、Bedrock。在直接和网关/代理模式下都有效。

> [!WARNING]
> **Vertex AI 身份验证**
>
> 当 `options.WithTokenSource` 提供访问 token 时，Vertex AI 上的 Gemini 支持 transport 包装器。没有显式 token 源时，包装器选择 Gemini API 后端而不是 ADC 管理的 Vertex 客户端。对于 Model Garden，使用 `vertexai.NewClientWithTokenSource`（或 `anthropic/vertex.NewClientWithTokenSource`）绕过 ADC 并在每个请求的上下文中解析凭据。

在**网关模式**下，包装器在每个 LLM 请求上调用，因为网关客户端为短期 auth token 在每次调用时重建。在**直接模式**下，它在客户端构建时调用一次。速率限制响应（HTTP 429）被运行时分类为不可重试，导致模型链跳到下一个回退，因此跟踪每请求结果的包装器将观察这些为失败而不是重试调用。

从您的包装器函数返回 `nil` 是不允许的；Docker Agent 记录警告并保持原始 transport。

## 请求时 Token 身份验证

使用 `options.WithTokenSource` 向 OpenAI 提供商客户端提供短期 bearer token，在每个请求上刷新，而不是从环境变量中读取一次。

```go
import (
    "context"

    "github.com/docker/docker-agent/pkg/model/provider/openai"
    "github.com/docker/docker-agent/pkg/model/provider/options"
)

tokenSource := options.TokenSource(func(ctx context.Context) (string, error) {
    // 解析或刷新 bearer token，例如从 OAuth2 token 源。
    return fetchAccessToken(ctx)
})

client, err := openai.NewClient(ctx, &latest.ModelConfig{
    Provider: "openai",
    Model:    "gpt-4o",
}, env, options.WithTokenSource(tokenSource))
```

OpenAI 客户端在回退到 `token_key` 之前检查配置的 `TokenSource`，并使用它在 HTTP 和 WebSocket 请求上设置 `Authorization` 头。静态 API-key、ChatGPT 和网关 auth 路径不受影响。`FromModelOptions` 往返 token 源，因此克隆的提供商配置保留它。除非提供了 `options.WithTokenSource`，否则 Vertex AI Model Garden 的默认构造函数通过 ADC 刷新 GCP 访问 token。其 `NewClientWithTokenSource` 构造函数改为接受主机管理的请求时 token 源；该路径上既不咨询主机凭据文件也不咨询实例元数据。

## 克隆提供商

在为辅助请求调整提供商时，使用经过检查的 `provider.Clone` API。选项按顺序应用；后面的覆盖获胜。

```go
summaryModel, err := provider.Clone(ctx, model,
    options.WithStructuredOutput(nil),
    options.WithMaxTokens(4096),
    options.WithCompacting(),
)
if err != nil {
    return fmt.Errorf("creating summary model: %w", err)
}
```

通过 `provider.Registry` 构建的提供商保留其重建函数、环境和路由模型引用。自定义实现必须提供 `contracts.Config.RebuildProvider`（或 `SetProviderRebuilder`），包括在测试替身中。缺少重建支持返回 `provider.ErrNoRebuilder`；重建错误被包装在 `*provider.CloneError` 中并支持 `errors.Is` / `errors.As`。

克隆隔离可变模型配置、自定义提供商定义和结构化输出 schema。Transport 包装器、token 源回调和 models.dev 存储保持共享服务。公共选项设置器保留引用语义；隔离在克隆时发生。标量类型和精确数值被保留。`provider_opts` 中的值、schema 和自定义提供商必须是可复制的标量、映射、切片、数组或普通结构。函数、通道、不安全指针、循环值和具有未导出引用承载字段的结构以 `provider.ErrUncopyableConfig` 失败关闭，而不是 panic 或共享可变状态。副本限制在 128 层和 100,000 个访问值内。累积克隆保留显式结构化输出移除、网关清除和无思考覆盖。提供给 `Clone` 的非零 `WithMaxTokens` 上限覆盖直接、匹配路由和回退限制，受现有提供商 token 下限约束。累积克隆在省略或为零时保留该上限；最后一个非零上限获胜，包括在一次克隆调用内。普通构建时 `WithMaxTokens(0)` 重置语义不变。命名路由定义在构建时捕获并为每个子项复制，因此后续输入映射变更不会更改克隆。

配置声明的关闭思考（`none` 或 `0`，包括提供商默认值）在规范化之前作为选项保留。重建也将该选项应用于每个叶的配置，因此配置驱动和选项驱动的提供商一致。路由子项继承严格关闭覆盖和显式克隆上限。普通构建时路由器限制仍然保持每个子项的 token 默认值不变。

`CloneWithOptions` 保留其公共签名但已弃用。失败时，它返回一个仅错误提供商，其流创建返回克隆错误。它从不在原始提供商上执行推理，也不暴露其可选的嵌入、上下文发现或压缩能力。

| 调用者 | 克隆失败行为 |
| --- | --- |
| 会话标题 | 尝试下一个配置的候选；耗尽不会中断聊天。 |
| MCP 采样，有或没有工具 | 在推理之前返回可操作的克隆错误。 |
| LLM 压缩 | 报告失败并保持会话历史不变。 |
| 压缩窗口解析 | 经过检查的解析器返回零加错误；LLM 压缩路径报告它。UI 仪表保持尽力而为。 |

钩子提供的摘要和提供商原生压缩在没有可克隆摘要模型的情况下仍然可用。对于 Model Garden，目录身份和调度身份是分开的：`ModelConfig` 提供能力查找，而 `DispatchConfig` / `CloneSource()` 保留原始 Google 配置以供重建。ADC 和请求上下文 token 源都保留原生 Vertex transport、项目、位置和 URL 中模型语义。Model Garden token 源优先级是显式 `NewClientWithTokenSource` 参数，然后是存储的 `options.WithTokenSource`，然后是 ADC。仅为目标 Google 提供商注册该源，而不是作为不相关路由模型的进程范围选项。

此 API 更改不添加 YAML 配置表面或 schema 版本。

## 使用不同的提供商

```go
import (
    "github.com/docker/docker-agent/pkg/model/provider/anthropic"
    "github.com/docker/docker-agent/pkg/model/provider/gemini"
    "github.com/docker/docker-agent/pkg/model/provider/openai"
)

// OpenAI
openaiClient, _ := openai.NewClient(ctx, &latest.ModelConfig{
    Provider: "openai",
    Model:    "gpt-4o",
}, env)

// Anthropic
anthropicClient, _ := anthropic.NewClient(ctx, &latest.ModelConfig{
    Provider: "anthropic",
    Model:    "claude-sonnet-4-5",
}, env)

// Google Gemini
geminiClient, _ := gemini.NewClient(ctx, &latest.ModelConfig{
    Provider: "google",
    Model:    "gemini-3.5-flash",
}, env)
```

## 会话选项

```go
import "github.com/docker/docker-agent/pkg/session"

sess := session.New(
    // 为会话设置标题
    session.WithTitle("Code Review Task"),

    // 添加用户消息
    session.WithUserMessage("Review this code for bugs"),

    // 限制迭代次数
    session.WithMaxIterations(20),
)
```

## 错误处理

```go
messages, err := rt.Run(ctx, sess)
if err != nil {
    if errors.Is(err, context.Canceled) {
        // 用户取消
        log.Println("Operation cancelled")
        return nil
    }
    if errors.Is(err, context.DeadlineExceeded) {
        // 超时
        log.Println("Operation timed out")
        return nil
    }
    // 其他错误
    return fmt.Errorf("runtime error: %w", err)
}

// 检查事件流中的错误
for event := range rt.RunStream(ctx, sess) {
    if errEvent, ok := event.(*runtime.ErrorEvent); ok {
        return fmt.Errorf("stream error: %s", errEvent.Error)
    }
}
```

## 完整示例

请参阅 [examples/golibrary](https://github.com/docker/docker-agent/tree/main/examples/golibrary) 目录获取完整的工作示例：

- `simple/` — 没有工具的基本 Agent
- `tool/` — 自定义工具实现
- `stream/` — 流式事件处理
- `multi/` — 带有子 Agent 的多 Agent
- `builtintool/` — 使用内置工具
- `yamlstrict/` — 使用手选提供商/工具集和严格模式加载 YAML（文件或 OCI）
