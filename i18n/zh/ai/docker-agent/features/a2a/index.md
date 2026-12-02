---
title: A2A 协议
description: 通过 Google 的 Agent-to-Agent (A2A) 协议暴露 Docker Agent 代理，实现与其他代理框架的互操作性。
---

# A2A 协议

_通过 Google 的 Agent-to-Agent (A2A) 协议暴露 Docker Agent 代理，实现与其他代理框架的互操作性。_

## 概述

`docker agent serve a2a` 命令启动一个 A2A 服务器，使用 [A2A 协议](https://a2a-protocol.org/latest/)暴露您的代理。这使得 Docker Agent 和其他支持 A2A 的代理框架之间能够进行通信。

> [!WARNING]
> **早期支持**
>
> A2A 支持功能可用但仍在演进中。工具调用、工件和内存功能的 A2A 集成有限。请参阅下方的限制说明。

## 使用方法

```bash
# 为代理启动 A2A 服务器
$ docker agent serve a2a ./agent.yaml

# 指定自定义地址
$ docker agent serve a2a ./agent.yaml --listen 127.0.0.1:9000

# 使用来自 OCI 注册表的代理
$ docker agent serve a2a myorg/agent:tag
```

## 标志

有关所有标志、默认值和共享运行时选项，请参阅 [CLI 参考](/ai/docker-agent/features/cli/#docker-agent-serve-a2a)。

## 身份验证和网络暴露

回环监听器可以在没有身份验证的情况下运行。非回环监听器需要 `--auth-token`，除非 `--insecure-no-auth` 明确承认了暴露风险。
客户端必须为代理卡发现和 JSON-RPC 调用发送 `Authorization: Bearer <token>`。使用 `--cors-origin` 配置浏览器访问；它接受逗号分隔的字面源或 `~` 前缀的正则表达式，并且仅允许匹配源的凭据。

```bash
$ docker agent serve a2a ./agent.yaml --auth-token "$A2A_TOKEN" \
    --cors-origin http://localhost:3000
```

## 工具安全性和迁移

A2A 会话默认使用 `restricted` 工具安全策略。优先级为 `--safety` 标志，然后是代理 YAML，然后是运行时 YAML。YAML 可以选择 `strict`、`balanced` 或 `restricted`；`safety: autonomous` 会停止启动并指示操作员使用 `--safety autonomous`。该 CLI 标志是自主工具执行的唯一主动选择。

现有部署应在升级前选择明确的策略。迁移 027 将现有会话标记为 `run`，因此它们不能通过 `/invoke` 恢复；客户端必须启动新的 A2A 上下文。与另一个会话冲突的 A2A 上下文 ID 将被拒绝，而不会更改该会话。

降级到早于迁移 027 的二进制文件会失败，因为会话数据库具有更新的架构（`ErrNewerDatabase`）。恢复旧数据库，或使用包含该迁移的二进制文件。恢复更改时不要删除迁移目录条目。

## 恢复对话

具有相同 A2A 上下文 ID 的调用将恢复存储的对话。在每次恢复运行之前，Docker Agent 重新应用所选代理的 `max_iterations`、`max_consecutive_tool_calls`、`max_old_tool_call_tokens` 和 `max_tool_result_tokens`。这将恢复未持久化的限制，并使用当前加载的配置而不是过时的会话值。零值或负值保留其文档记录的默认/无限语义。

恢复保留对话历史、标题和工作区。现有安全策略将保留或收紧到服务器的安全上限，从不放宽。

## 功能特性

- **可配置监听器** — 默认监听 `127.0.0.1:8082`；使用 `--listen` 选择其他地址或端口
- **代理卡** — 提供标准 A2A 代理元数据
- **完整的 Docker Agent 功能** — 支持所有工具、模型和网关功能
- **多种来源** — 从文件或 OCI 注册表加载代理

> [!TIP]
> **另请参阅**
>
> 要通过 MCP 暴露代理，请参阅 [MCP 模式](/ai/docker-agent/features/mcp-mode/)。要进行基于 stdio 的集成，请参阅 [ACP](/ai/docker-agent/features/acp/)。要使用 HTTP API，请参阅 [API 服务器](/ai/docker-agent/features/api-server/)。

## 当前限制

- 工具调用在内部处理，不作为单独的 A2A 事件暴露
- A2A 工件支持尚未集成
- A2A 内存功能尚未集成
- 多代理（子代理）场景需要进一步工作
