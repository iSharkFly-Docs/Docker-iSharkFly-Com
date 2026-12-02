---
title: sbx ls
description: 列出沙箱
---

# sbx ls

**描述：** 列出沙箱

**用法：** `sbx ls [flags]`

## 描述

列出所有沙箱及其代理、状态、发布的端口和工作区。


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |
| `-q`, `--quiet` |  | 仅显示沙箱名称 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx ls

# 仅名称，用于脚本
sbx ls -q

# 机器可读输出
sbx ls --format json
```
