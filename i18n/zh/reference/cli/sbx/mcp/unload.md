---
title: sbx mcp unload
description: 从运行中的沙箱卸载 MCP 服务器
---

# sbx mcp unload

**描述：** 从运行中的沙箱卸载 MCP 服务器

**用法：** `sbx mcp unload NAME --sandbox SANDBOX [flags]`

## 描述

从运行中的沙箱网关分离 MCP 服务器。
连接的代理通过标准 MCP tools/list_changed 通知立即停止看到服务器的工具 — 无需重启代理。沙箱重启时不会恢复该服务器。

服务器仍保留在本地 MCP 存储中注册；使用 'sbx mcp load' 再次加载，或使用 'sbx mcp rm' 移除注册。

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
# 从运行中的沙箱 'my-sbx' 卸载 'notion' 服务器。
sbx mcp unload notion --sandbox my-sbx
```
