---
title: sbx mcp rm
description: 移除已注册的 MCP 服务器
---

# sbx mcp rm

**描述：** 移除已注册的 MCP 服务器

**用法：** `sbx mcp rm NAME [flags]`

## 描述

移除已注册的 MCP 服务器及其 OAuth 凭据。

使用 --registration-only 仅移除本地注册而不启动守护进程或访问凭据。这也会移除注册保存的环境所有权和批准，包括损坏或孤立的注册。存储的凭据会保留，沙箱网关中已运行的 MCP 进程不会停止。对于不受信任的注册，首先停止选定的守护进程；这会中断其所有沙箱网关。之后批准的 env run 可以再次注册声明的服务器。使用 --sandbox 选择环境拥有的注册。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 跳过确认提示 |
| `--registration-only` |  | 仅移除本地注册而不启动守护进程；保留凭据和运行的 MCP 进程 |
| `--sandbox` |  | 拥有的沙箱（需要 --registration-only） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx mcp rm notion
sbx mcp rm --registration-only notion
sbx mcp rm --registration-only notion --sandbox my-sbx
```
