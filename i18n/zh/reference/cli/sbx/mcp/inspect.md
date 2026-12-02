---
title: sbx mcp inspect
description: 显示 MCP 服务器详细信息
---

# sbx mcp inspect

**描述：** 显示 MCP 服务器详细信息

**用法：** `sbx mcp inspect NAME [flags]`

## 描述

显示唯一的 MCP 注册。共享名称需要选择拥有的沙箱。


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |
| `--sandbox` |  | 拥有的沙箱 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx mcp inspect notion
sbx mcp inspect notion --sandbox my-sbx

# 用于脚本的机器可读输出
sbx mcp inspect notion --json
```
