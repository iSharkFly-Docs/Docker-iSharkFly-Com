---
title: 代码模式
description: 让代理编写 JavaScript 来在一个回合中编排多个工具调用，而不是逐个调用工具。
---

# 代码模式

_让代理编写 JavaScript 来在一个回合中编排多个工具调用，而不是逐个调用工具。_

## 什么是代码模式

默认情况下，模型一次调用一个工具：它发出一个工具调用，等待结果，然后决定下一步调用什么。对于将许多工具调用链接在一起的任务——"列出每个未解决的问题，然后为每个问题获取其评论，然后总结"——这意味着每个步骤都需要一次模型往返。

**代码模式**用单个工具 `run_tools_with_javascript` 替换代理的各个工具，该工具运行 JavaScript 脚本。包装的工具作为返回 Promise 的 JavaScript 函数暴露给该脚本；一些工具仍然可以直接调用（请参阅[限制和安全说明](#限制和安全说明)）。脚本支持顶级 `await`；对于依赖调用使用 `await`，对于独立调用使用 `Promise.all` 并行运行。模型编写一个脚本，根据需要调用多个工具，组合和过滤结果，并返回单个字符串——所有这些都在一个工具调用中完成。

## 启用代码模式

在代理上设置 `code_mode_tools: true`：

```yaml
# examples/code_mode.yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: Demonstrates the use of Code Mode with tools
    instruction: Use your tool to help the user with their github requests.
    code_mode_tools: true
    commands:
      demo: How many issues in docker/docker-agent have a number that is prime?
    toolsets:
      - type: mcp
        ref: docker:github-official
```

代理上配置的每个工具集（这里是 GitHub MCP 服务器）都被包装：模型不再看到单独的 GitHub 工具，只看到 `run_tools_with_javascript`，每个包装的工具在其描述中记录为 TypeScript 接口、类型别名和函数声明。

要为运行中的每个代理强制使用代码模式，而不管其单独的配置如何，请使用 `--code-mode-tools` CLI 标志（或等效的 `--code-mode-tools` [运行时配置标志](/ai/docker-agent/features/cli/#runtime-configuration-flags)，被 `run`、`run --exec`、`serve api`、`serve mcp` 和其他加载代理的命令接受）：

```bash
$ docker agent run agent.yaml --code-mode-tools
```

## 并行工具调用

每个工具调用立即启动并返回一个 Promise。在使用其结果之前 await 一个调用，或使用 `Promise.all` 分组独立调用：

```javascript
const results = await Promise.all([
  SearchIssues({query: "repo:docker/docker-agent is:open is:issue"}),
  SearchIssues({query: "repo:docker/docker-agent is:open is:pr"}),
]);
return results.join("\n");
```

使用工具描述中列出的函数名称和参数。工具失败会拒绝其 Promise，可以使用 `try`/`catch` 或 `Promise.allSettled` 处理。未处理的拒绝在响应中包含工具调用历史。所有启动的工具调用在脚本响应返回之前完成，除非执行被取消；如果一个失败，并行调用不会回滚。现有脚本必须在检查或组合工具结果之前 await 它们。

## 工具调用可见性

两个终端 UI 都显示带有语法高亮的 JavaScript 脚本，然后是它调用的各个工具调用。调用保持调用顺序，即使并行调用以不同顺序完成。每个内部调用显示其自己的执行状态、流式输出（当工具支持时）和结果或错误。

终端 UI 隐藏外部脚本的结果、`stdout` 和 `stderr`，以避免重复内部工具结果。完整的脚本响应仍然返回给模型。

API 事件消费者接收内部调用的标准 `tool_call`、`tool_call_output` 和 `tool_call_response` 事件，具有唯一的调用 ID 和内部工具的定义。这些事件仅用于实时显示：内部调用不会向模型对话或保存的会话历史添加单独的消息。它们也不会引入额外的批准提示；请参阅[与权限和工具批准的交互](#与权限和工具批准的交互)。

## 何时有帮助

当代理的任务通常需要**许多工具调用链接在一起**时，特别是中间有条件逻辑或过滤时，启用代码模式是值得的——例如，分页浏览大型结果集、交叉引用多个 API 调用，或在模型看到之前将大型有效负载减少到它实际需要的几个字段。每个这样的操作变成一个模型回合而不是多个，这既减少了延迟，也减少了工具调用/响应往返的令牌消耗。

它不是直接工具调用的通用替代品：对于每个回合主要进行一两个独立工具调用的代理，代码模式增加了编写和推理脚本的开销，却没有真正的好处。

## 限制和安全说明

- **一个字符串结果。** 脚本必须返回一个字符串；如果某些东西的行为不符合预期，请在脚本内部使用 `console.*` 打印调试信息——它与结果一起作为 `stdout`/`stderr` 返回给模型，但不会被终端 UI 显示。
- **失败可诊断。** 如果脚本抛出或意外返回，响应包括它在失败前进行的工具调用（名称、参数和结果或错误），因此模型可以看到发生了什么并在下一次尝试中调整脚本。
- **并非每个工具都被包装。** `todo` 类别中的工具和可重复工具（如 `random_int` 和 `get_datetime`）保持为普通工具可直接调用。可重复工具在脚本内部不可用，因此成功的调用保留其重复循环豁免，而不会豁免失败或不相关的脚本。
- **脚本在嵌入式、沙箱化的 JS 引擎中运行**（[goja](https://github.com/dop251/goja)），不是 Node.js 或浏览器：除了注入其中的工具函数外，没有文件系统、网络或进程访问。
- **支持部分启动。** 如果一个工具集初始化失败（例如，无法连接的 MCP 服务器），代码模式仍然可用于成功加载的工具集。失败的工具集从 JavaScript 环境中省略，并在后续回合中重试。失败首次发生时会发出警告，但在失败持续期间的后续回合中不会。当工具集恢复时，其工具会静默重新出现在环境中。当失败的工具集的原因是可重试的（例如，MCP 服务器或 RAG 知识库遇到速率限制）时，其重试由与代码模式外使用的相同[退避门](/ai/docker-agent/tools/mcp/#lifecycle-auto-restart-profiles)控制，而不是在每个回合重试。

## 与权限和工具批准的交互

[权限](/ai/docker-agent/configuration/permissions/)和交互式工具调用批准在**运行时分派模型请求的工具调用**时执行——启用代码模式后，这包括 `run_tools_with_javascript` 和任何保持可直接调用的工具。脚本从该 JavaScript 内部进行的各个工具调用直接调用，**不**经过第二轮权限检查或批准提示。

实际上，这意味着启用 `code_mode_tools` 将批准粒度从"每个工具调用一个提示"压缩为"整个脚本一个提示"。将该单一批准视为授权脚本的工具集可能执行的所有操作：

> [!WARNING]
> **更粗粒度的批准**
>
> 批准 `run_tools_with_javascript` 调用会批准它可能在内部调用的每个工具，包括那些在[权限](/ai/docker-agent/configuration/permissions/)下本来需要单独 `ask` 或被 `deny` 模式阻止的工具。如果代理的工具集包含任何破坏性内容，请在启用代码模式之前考虑该代理是否可以接受代码模式的更粗粒度。委托给单独的非代码模式代理也不是出路：一旦 `code_mode_tools` 启用，[handoff](/ai/docker-agent/tools/handoff/) 和 [transfer_task](/ai/docker-agent/tools/transfer-task/) 本身就像任何其他工具一样被包装，但它们没有代码模式兼容的处理程序——如果模型的脚本尝试调用它们，它会得到 `tool "handoff" is not available in code mode`。这只排除了模型*选择*从脚本内部委托：代理上配置的 `force_handoff` 目标在代理的回合自然停止后仍然确定性地运行，不管代码模式如何，因为它由运行时在代码模式替换的工具调用分派路径之外应用。对于需要交接或转移到持有破坏性工具集的任何代理，保持 `code_mode_tools` 关闭。
