---
title: sbx mcp
description: 管理 MCP 服务器
---

# sbx mcp

**描述：** 管理 MCP 服务器

**用法：** `sbx mcp COMMAND`

## 描述

注册和管理用于沙箱会话的 MCP 服务器。


## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx mcp add`](/reference/cli/sbx/mcp/add) | 注册 MCP 服务器 |
| [`sbx mcp auth`](/reference/cli/sbx/mcp/auth/) | 授权 MCP 服务器 |
| [`sbx mcp inspect`](/reference/cli/sbx/mcp/inspect) | 显示 MCP 服务器详细信息 |
| [`sbx mcp load`](/reference/cli/sbx/mcp/load) | 将已注册的 MCP 服务器加载到沙箱中 |
| [`sbx mcp ls`](/reference/cli/sbx/mcp/ls) | 列出 MCP 服务器 |
| [`sbx mcp rm`](/reference/cli/sbx/mcp/rm) | 移除已注册的 MCP 服务器 |
| [`sbx mcp unload`](/reference/cli/sbx/mcp/unload) | 从运行中的沙箱卸载 MCP 服务器 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
