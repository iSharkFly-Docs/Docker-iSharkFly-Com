---
title: sbx schedule rm
description: 移除计划
---

# sbx schedule rm

**描述：** 移除计划

**用法：** `sbx schedule rm SCHEDULE_ID [flags]`

## 描述

移除计划使其不再启动更多运行。

如果计划在读取后已更改，移除将失败；请检查它并重试。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 跳过确认提示 |
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx --cloud schedule rm 0b5c6f3e-1d2a-4c8e-9f70-2a6d1e4b8c31
```
