---
title: MCP 目录工具
description: 让智能体按需从 Docker MCP 目录发现和激活远程 MCP 服务器。
---

# MCP 目录工具

_让智能体按需从 Docker MCP 目录发现和激活远程 MCP 服务器。_

## 概述

`mcp_catalog` 工具集使智能体能够访问 [Docker MCP 目录](https://hub.docker.com/search?q=&type=mcp)的精选子集——此子集中的每个服务器都可以通过 **streamable-http** 传输访问，因此 Docker Agent 可以直接与它通信，无需 MCP 网关或本地子进程。

服务器**默认不**激活。相反，工具集暴露一小组元工具，智能体用来在回合展开时搜索、启用和禁用服务器。来自未启用服务器的工具保持隐藏，因此提示不会被智能体永远不会使用的数百个工具定义淹没。

> [!NOTE]
> **何时使用**
>
> 当您希望智能体_在运行时决定_它需要哪些第三方服务（Notion、Stripe、Brave Search……）而不是预先在 YAML 中固定该决定时，使用 `mcp_catalog`。对于固定的服务器集，直接使用 [`type: mcp`](/ai/docker-agent/configuration/tools/#mcp-tools) 声明每个——目录添加了一层纯 `type: mcp` 条目不需要的元工具。

## 配置

```yaml
toolsets:
  - type: mcp_catalog
```

目录嵌入在 `docker-agent` 二进制文件中，每次发布时刷新。默认情况下，提供嵌入子集中的每个服务器。

### 限制提供的服务器

两个可选列表缩小工具集提供的范围，因此智能体看到的是聚焦的、可预测的菜单而不是完整目录：

- **`allowed_servers`**——当非空时，**仅**这些目录服务器 ID 可搜索和启用；其他所有条目都被隐藏。
- **`blocked_servers`**——从提供的集合中删除单个 ID。它在 `allowed_servers` **之后**应用，因此同时列在两者中的服务器被阻止（阻止优先于允许）。

两者都接受服务器 ID（`search_remote_mcp_servers` 返回的 `id` 字段）。空或省略的列表禁用该过滤器。

```yaml
toolsets:
  - type: mcp_catalog
    allowed_servers:
      - docker-docs
      - microsoft-learn
      - hugging-face
    blocked_servers:
      - gitmcp
```

## 元工具

最多五个工具暴露给模型。disable / reset-auth 对仅在至少启用一个服务器后出现，因此在智能体激活某些内容之前元工具表面保持最小。

| 工具                            | 何时可见            | 描述                                                                                                                                          |
| ------------------------------- | ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `search_remote_mcp_servers`     | 始终                  | 对 ID、标题、描述、类别和标签进行不区分大小写的模糊搜索。返回 ID、认证要求（`oauth` / `none`）和 URL。 |
| `enable_remote_mcp_server`      | 始终                  | 按 ID 激活服务器。**阻塞**直到连接（和任何所需的 OAuth 握手）完成；成功时服务器的工具立即生效，模型在同一回合继续用户的原始请求。 |
| `list_remote_mcp_servers`       | 始终                  | 显示当前启用的服务器及其连接状态。                                                                           |
| `disable_remote_mcp_server`     | 首次启用后      | 停止服务器并从活动集中删除其工具。                                                                              |
| `reset_remote_mcp_server_auth`  | 首次启用后      | 删除持久化的 OAuth 凭据，以便下次启用触发新的授权流程。对 `none` 服务器无操作。                       |

### 工作流

1. 智能体使用与用户意图匹配的关键字（`"notion"`、`"stripe"`、`"docs"`、`"browser"`、`"grafana"`……）调用 `search_remote_mcp_servers`。
2. 它选择匹配的服务器 ID 并调用 `enable_remote_mcp_server`。**`enable` 阻塞**直到 MCP 握手（和任何所需的 OAuth 流程）完成：
   - 成功时，服务器的工具在**同一回合**可用——智能体直接处理用户的原始请求，无需重新询问；
   - 失败时（用户关闭授权对话框、服务器拒绝），工具返回命名具体原因的错误结果，以便智能体可以恢复而不是假装服务器已连接。
3. 它像使用任何其他工具一样使用新激活的工具。
4. 完成后，它调用 `disable_remote_mcp_server` 从活动集中删除服务器。

## 认证

目录仅包含 Docker Agent 可以自行认证的服务器，因此有两种认证方式：

- **`oauth`**——`enable_remote_mcp_server` 通过引出管道（与 YAML 声明的远程 MCP 工具集使用的相同）显示授权 URL，并阻塞直到用户授权或取消。用户授权后，令牌持久化在操作系统密钥环中，并在后续运行中重复使用。使用 `reset_remote_mcp_server_auth` 擦除它们。如果用户关闭对话框，`enable` 返回命名拒绝的错误结果，以便智能体可以询问是否重试。
- **`none`**——无需认证。服务器在启用后立即可访问。

需要调用者提供 API 密钥的服务器故意从目录中排除。要使用这样的服务器，请使用 [`type: mcp`](/ai/docker-agent/configuration/tools/#mcp-tools) 明确声明它，并通过环境变量提供密钥。

## 示例

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: 可以按需从 Docker MCP 目录连接远程 MCP 服务器的智能体。
    instruction: |
      您可以按需发现和激活远程 MCP 服务器。
      使用 search_remote_mcp_servers 查找与
      用户意图匹配的服务器，然后使用 enable_remote_mcp_server 激活它。
      保守一些：只启用手头任务实际需要的服务器。
      使用 disable_remote_mcp_server 禁用不再需要的服务器。
    toolsets:
      - type: mcp_catalog
```

完整的可运行配置位于 [`examples/mcp_catalog.yaml`](https://github.com/docker/docker-agent/blob/main/examples/mcp_catalog.yaml)。精选的 allow/block 列表变体位于 [`examples/mcp_catalog_filtered.yaml`](https://github.com/docker/docker-agent/blob/main/examples/mcp_catalog_filtered.yaml)。

## 注意事项和限制

- **仅限 Streamable-http。**目录故意排除需要本地子进程或 MCP 网关的服务器——请改用 [`type: mcp`](/ai/docker-agent/configuration/tools/#mcp-tools) 声明这些。
- **目录成员资格在版本之间变化。**可用服务器集随每个 Docker Agent 版本更新，因为集成被添加或删除。一个版本中存在的服务器可能不会出现在下一个版本中。
- **阻塞启用。**DNS、TCP、MCP 握手和任何 OAuth 流程在 `enable_remote_mcp_server` 内同步发生，以便智能体在同一回合获得确定性结果。然而，在启动时，运行时以非交互方式探测工具（`mcp.WithoutInteractivePrompts`）；OAuth 待处理的服务器在那里快速失败，并被静默延迟到下一个交互回合——包括仅侧边栏的工具计数传递，其中对话框是不可能的。
- **无提示发现。**MCP 提示查找（`/prompts`）直接遍历 YAML 声明的 `mcp` 工具集；通过目录激活的服务器暴露的提示不会显示。工具——主要接口——工作正常。
- **构建时冻结。**服务器列表嵌入在二进制文件中。新条目随每个 Docker Agent 版本一起发布。

> [!TIP]
> **与权限配对**
>
> 由于智能体决定与哪些第三方服务通信，此工具集与周围工具（文件系统写入、shell 命令）上的明确[权限](/ai/docker-agent/configuration/permissions/)配合使用效果最好，这样误路由的服务器无法在不被注意的情况下泄露数据。
