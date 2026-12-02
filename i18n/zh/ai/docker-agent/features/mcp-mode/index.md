---
title: MCP 模式
description: 将您的 Docker Agent 代理暴露为 MCP 工具，供 Claude Desktop、Claude Code 和其他 MCP 兼容应用程序使用。
---

# MCP 模式

_将您的 Docker Agent 代理暴露为 MCP 工具，供 Claude Desktop、Claude Code 和其他 MCP 兼容应用程序使用。_

## 为什么使用 MCP 模式？

`docker agent serve mcp` 命令使您的代理可供任何支持[模型上下文协议](https://modelcontextprotocol.io/)的应用程序使用。这意味着您可以：

- 直接在 **Claude Desktop** 或 **Claude Code** 中使用自定义代理
- 跨不同应用程序共享专业代理
- 构建可从任何 MCP 客户端使用的可重用代理团队
- 将领域特定代理集成到现有工作流中

> [!NOTE]
> **什么是 MCP？**
>
> [模型上下文协议](https://modelcontextprotocol.io/)是连接 AI 工具的开放标准。另请参阅[远程 MCP 服务器](/ai/docker-agent/features/remote-mcp/)以连接到云服务。

## 基本用法

```bash
# 暴露本地配置（stdio 传输，默认）
$ docker agent serve mcp ./agent.yaml

# 从注册表暴露
$ docker agent serve mcp myorg/agent:tag

# 设置工作目录
$ docker agent serve mcp ./agent.yaml --working-dir /path/to/project
```

## 传输方式

默认情况下，`serve mcp` 使用 stdio 传输——非常适合将服务器作为子进程生成的客户端（Claude Desktop、Claude Code、Cursor 等）。

要改为通过流式 HTTP 暴露 MCP 服务器，传递 `--http`：

```bash
# 在默认的 127.0.0.1:8081 上使用流式 HTTP 传输
$ docker agent serve mcp ./agent.yaml --http

# 覆盖监听地址/端口；非回环 HTTP 需要身份验证
$ docker agent serve mcp ./agent.yaml --http --listen 0.0.0.0:9090 --auth-token "$MCP_BEARER_TOKEN"
```

| 标志                   | 默认值             | 描述                                                                                                 |
| ---------------------- | ------------------ | ---------------------------------------------------------------------------------------------------- |
| `--http`               | `false`            | 使用流式 HTTP 传输而不是 stdio。                                                                     |
| `-l`, `--listen`       | `127.0.0.1:8081`   | 启用 `--http` 时监听的地址。                                                                         |
| `-a`, `--agent`        | 所有代理           | 暴露单个命名代理而不是配置中的每个代理。                                                             |
| `--tool-name`          | （无）             | 覆盖客户端调用的 MCP 工具标识符（默认为代理名称）；仅在暴露一个代理时有效。                           |
| `--auth-token`         | （无）             | 要求此 Bearer 令牌用于 HTTP 请求。非回环 HTTP 需要，除非明确覆盖。                                   |
| `--insecure-no-auth`   | `false`            | 允许未经身份验证的非回环 HTTP。仅在受信任的身份验证边界后面使用。                                     |
| `--safety`             | `restricted`       | HTTP 请求的工具安全策略。CLI 值覆盖代理/运行时配置。                                                 |
| `--mcp-keepalive`      | `0`                | MCP 保活 ping 之间的间隔（例如 `30s`）；`0` 禁用保活。仅当通过 stdio 提供代理时——与 `--http` 和 `--attach` 一起被拒绝。 |

运行时配置标志如 `--working-dir`、`--env-from-file`、`--models-gateway` 和钩子标志也可用——请参阅 [CLI 参考](/ai/docker-agent/features/cli/)。

HTTP 传输是**无状态的**，根据 MCP 规范修订 `2026-07-28`：现代客户端通过 `server/discover` 协商，不发出 `Mcp-Session-Id`，只服务 POST 请求（GET 和 DELETE 回答 `405 Method Not Allowed`）。使用旧协议修订版的客户端继续工作——遗留的 `initialize` 握手被接受并带有每个请求的状态。但是，依赖独立 GET 流或会话 `DELETE` 拆除的旧有状态客户端必须升级到（或切换到）与无状态流式 HTTP 兼容的客户端。因为无状态传输没有服务器发起的 ping，`--mcp-keepalive` 与 `--http` 一起被拒绝；保活在 stdio 传输上仍然可用。

## HTTP 安全性

HTTP MCP 默认绑定到回环地址。非回环的 `--listen` 地址需要 `--auth-token`；仅当受信任的反向代理或网络边界对客户端进行身份验证时才使用 `--insecure-no-auth`。安全策略按以下顺序解析：`--safety`、代理配置、运行时配置，然后是 `restricted`。这些仅限 HTTP 的标志不影响 stdio 或 `--attach` 操作。

## 与 Claude Desktop 一起使用

将配置添加到您的 Claude Desktop MCP 设置文件：

- **macOS：** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows：** `%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "myagent": {
      "command": "/usr/local/bin/docker",
      "args": [
        "agent", 
        "serve",
        "mcp",
        "myorg/coder",
        "--working-dir",
        "/home/user/projects"
      ],
      "env": {
        "ANTHROPIC_API_KEY": "your_key_here",
        "OPENAI_API_KEY": "your_key_here"
      }
    }
  }
}
```

更新配置后重新启动 Claude Desktop。

## 与 Claude Code 一起使用

```bash
$ claude mcp add --transport stdio myagent \
  --env OPENAI_API_KEY=$OPENAI_API_KEY \
  --env ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
  -- docker agent serve mcp myorg/agent:tag --working-dir $(pwd)
```

## MCP 模式中的多代理

当您通过 MCP 暴露多代理配置时，每个代理在 MCP 客户端中成为一个单独的工具：

```yaml
agents:
  root:
    model: anthropic/claude-sonnet-4-5
    description: Main coordinator
    sub_agents: [designer, engineer]
  designer:
    model: openai/gpt-5-mini
    description: UI/UX design specialist
  engineer:
    model: anthropic/claude-sonnet-4-5
    description: Software engineer
```

所有三个代理（`root`、`designer`、`engineer`）都在 Claude Desktop 或 Claude Code 中显示为单独的工具。

## 故障排除

- **代理未显示：** 验证 `docker-agent` 二进制路径并重新启动 MCP 客户端
- **权限错误：** 确保 `docker-agent` 具有执行权限（`chmod +x`）
- **缺少 API 密钥：** 在 `env` 部分传递所有必需的密钥
- **工作目录问题：** 验证 `--working-dir` 路径存在且可访问
