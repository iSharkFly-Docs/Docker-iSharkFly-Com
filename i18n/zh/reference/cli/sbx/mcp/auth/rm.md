---
title: sbx mcp auth rm
description: 移除 MCP 服务器 OAuth 凭据
---

# sbx mcp auth rm

**描述：** 移除 MCP 服务器 OAuth 凭据

**用法：** `sbx mcp auth rm [SERVER] [flags]`

## 描述

移除已注册 MCP 服务器的 OAuth 凭据。

使用本地网关或服务器注册中的 OAuth 覆盖时，凭据存储在本地。否则，托管的 MCP 控制平面管理它们。

此命令不会移除本地 MCP 服务器注册。使用 'sbx mcp rm' 移除注册。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all` |  | 应用于所有已注册的 OAuth 服务器 |
| `-f`, `--force` |  | 跳过确认提示 |
| `--format` | `text` | 输出格式："text" 或 "json" |
| `--json` |  | 以 JSON 格式输出 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx mcp auth rm --all
sbx mcp auth rm notion
sbx mcp auth rm notion --format=json
```
