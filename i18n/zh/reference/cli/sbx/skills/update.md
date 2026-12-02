---
title: sbx skills update
description: 更新从仓库添加的技能
---

# sbx skills update

**描述：** 更新从仓库添加的技能

**用法：** `sbx skills update [SKILL...] [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在进行测试和反馈，因为其功能或设计可能在版本之间发生变化而不发出警告，或者可能在将来的版本中完全删除。

## 描述

下载使用 'sbx skills add' 安装的技能的最新版本。更新的技能会被完全替换，包括任何本地更改。

没有名称时，更新从仓库添加的每个技能。指定一个或多个名称以仅更新那些技能。使用 'sbx skills import' 安装的技能必须先从仓库添加才能更新。

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 更新从仓库添加的每个技能
sbx skills update

# 更新一个技能
sbx skills update my-skill
```
