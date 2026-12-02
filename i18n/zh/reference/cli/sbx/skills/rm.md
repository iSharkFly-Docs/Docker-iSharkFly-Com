---
title: sbx skills rm
description: 移除已安装的技能
---

# sbx skills rm

**描述：** 移除已安装的技能

**用法：** `sbx skills rm SKILL... [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在进行测试和反馈，因为其功能或设计可能在版本之间发生变化而不发出警告，或者可能在将来的版本中完全删除。

## 描述

从 Docker Sandboxes 移除一个或多个已安装的技能。

正在运行的代理可能正在读取已安装的技能。移除不能撤销，需要确认；使用 --force 在脚本中跳过确认。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 跳过确认提示 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx skills rm my-skill

# 跳过确认提示
sbx skills rm --force my-skill
```
