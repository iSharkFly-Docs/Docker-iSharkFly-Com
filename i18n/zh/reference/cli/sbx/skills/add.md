---
title: sbx skills add
description: 从 Git 仓库添加技能
---

# sbx skills add

**描述：** 从 Git 仓库添加技能

**用法：** `sbx skills add REPOSITORY [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在进行测试和反馈，因为其功能或设计可能在版本之间发生变化而不发出警告，或者可能在将来的版本中完全删除。

## 描述

从 Git 仓库安装技能以在 Docker Sandboxes 中使用。仓库必须包含一个或多个有效的 SKILL.md 文件。

省略 --skill 时安装所有发现的技能。使用 --skill 一次或多次，或传递逗号分隔的列表，以仅安装命名的技能。替换已安装的技能需要确认；使用 --force 跳过提示。

仓库可以指定为 Git URL 或 GitHub owner/repository 简写。使用此命令安装的技能稍后可以用 'sbx skills update' 刷新。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 覆盖现有技能而不提示 |
| `-s`, `--skill` |  | 仅添加命名的技能（可重复或逗号分隔） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx skills add https://github.com/anthropics/skills --skill frontend-design
sbx skills add anthropics/skills --skill frontend-design --skill pdf
sbx skills add https://github.com/anthropics/skills --force
```
