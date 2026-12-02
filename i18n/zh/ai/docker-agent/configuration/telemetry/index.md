---
title: 遥测
description: Docker Agent 收集使用数据以帮助改进工具。遥测可以随时禁用。
---

# 遥测

_Docker Agent 收集使用数据以帮助改进工具。遥测可以随时禁用。_

首次启动时，Docker Agent 会显示有关遥测收集的通知，以便您始终了解情况。普通遥测事件异步发送；选定的错误事件在退出前同步发送。

## 禁用遥测

```bash
# 通过环境变量禁用
$ TELEMETRY_ENABLED=false docker agent run agent.yaml

# 或在您的 shell 配置文件中导出
$ export TELEMETRY_ENABLED=false
```

> [!NOTE]
> **默认设置**
>
> 遥测**默认启用**。设置 `TELEMETRY_ENABLED=false` 以选择退出。

## 收集的内容 ✅

- 命令名称、位置参数和成功/失败状态
- 代理名称和模型类型
- 工具名称以及调用是否成功或失败
- 令牌计数（输入/输出总计）和估计成本
- 会话元数据（持续时间、错误计数）

## 敏感数据

命令事件包括位置参数。对于 `run` 和 `exec`，这些可能包括提示、文件路径和注册表引用。错误事件还包括错误文本。不要假设遥测不包含机密或个人身份信息：两者都可能出现在参数或错误中。

对话记录和文件内容不会作为单独的遥测字段收集，但命令参数或错误中包含的文本仍可能被传输。在运行可能包含敏感数据的命令之前设置 `TELEMETRY_ENABLED=false`。

> [!TIP]
> **本地查看事件**
>
> 使用 `--debug` 在调试日志中查看遥测事件。启用的遥测仍会传输，在调试模式下使用 Docker 的预发布遥测端点。将其与 `TELEMETRY_ENABLED=false` 结合使用，以检查事件而不传输它们。

```bash
TELEMETRY_ENABLED=false docker agent run agent.yaml --debug
```

## 事件类型

遥测系统使用结构化的类型安全事件：

| 事件类型 | 追踪内容 |
| --- | --- |
| **Command** | 带有成功状态的 CLI 命令执行 |
| **Tool** | 带有计时和错误信息的代理工具调用 |
| **Token** | 按模型、会话和成本分类的 LLM 令牌使用 |
| **Session** | 带有开始/结束事件和聚合指标的代理会话生命周期 |

## 对于开发者

遥测自动包装所有命令。要记录其他事件，请使用基于上下文的 API：

```go
// 推荐：基于上下文的遥测（干净、可测试）
if telemetryClient := telemetry.FromContext(ctx); telemetryClient != nil {
    telemetryClient.RecordToolCall(ctx, "filesystem", "session-id", "agentName", time.Millisecond*500, nil)
    telemetryClient.RecordTokenUsage(ctx, "gpt-4", 100, 50, 0.01)
}

// 或使用直接调用
telemetry.TrackCommand(ctx, "run", args)
```

`Track()` 准备事件并异步发送。`TrackSynchronous()` 等待 HTTP 请求；命令错误追踪在进程退出前使用它。
