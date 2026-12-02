---
title: sbx mcp load
description: 将已注册的 MCP 服务器加载到沙箱中
---

# sbx mcp load

**描述：** 将已注册的 MCP 服务器加载到沙箱中

**用法：** `sbx mcp load NAME --sandbox SANDBOX [flags]`

## 描述

将先前注册的 MCP 服务器附加到沙箱的网关。
在运行中的沙箱中，连接的代理通过标准 MCP tools/list_changed 通知立即看到新服务器的工具 — 无需重启代理。停止的沙箱在下次启动时获得该服务器。

服务器必须已存在于本地 MCP 存储中（首先使用 'sbx mcp add' 注册）。同时支持远程/托管服务器和本地 stdio 服务器。

使用 --cloud：
将 MCP 服务器加载到运行中的云沙箱网关。

没有本地注册：云网关自己解析服务器名称，沙箱可以通过名称或 sbx_ ID 给出。连接的代理立即看到新服务器的工具。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--sandbox` |  | 目标沙箱名称（必需） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 注册，然后加载到运行中的沙箱 'my-sbx'。
sbx mcp add notion --url https://mcp.notion.com/mcp
sbx mcp load notion --sandbox my-sbx

# 本地 stdio 服务器。
sbx mcp add github --command npx --args @modelcontextprotocol/server-github
sbx mcp load github --sandbox my-sbx

# 云：通过名称或 ID 将网关已知的服务器加载到云沙箱
sbx --cloud mcp load notion --sandbox my-sbx
```
