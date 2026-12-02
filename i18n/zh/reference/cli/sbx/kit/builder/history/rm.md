---
title: sbx kit builder history rm
description: 移除工具包构建记录
---

# sbx kit builder history rm

**描述：** 移除工具包构建记录

**用法：** `sbx kit builder history rm [ARGS...] [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-y`, `--yes` |  | 跳过确认提示 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx kit builder history rm 3b6l9x

# 跳过确认提示
sbx kit builder history rm --yes 3b6l9x
```
