---
title: sbx skills import
description: 从支持的代理目录导入技能
---

# sbx skills import

**描述：** 从支持的代理目录导入技能

**用法：** `sbx skills import [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在进行测试和反馈，因为其功能或设计可能在版本之间发生变化而不发出警告，或者可能在将来的版本中完全删除。

## 描述

导入在此机器上为支持的编码代理安装的技能。按顺序检查目录：

1. ~/.agents/skills
2. ~/.claude/skills
3. ~/.config/opencode/skills
4. ~/.copilot/skills
5. ~/.cursor/skills
6. ~/.factory/skills

使用每个技能的第一个副本。导入会完全替换现有技能，包括移除过时的文件；--force 跳过确认。顶级目录符号链接会被跟随；技能内的符号链接会被跳过。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--dry-run` |  | 预览将导入的技能而不复制任何内容 |
| `-f`, `--force` |  | 覆盖现有技能而不提示 |
| `-v`, `--verbose` |  | 还列出不存在的检查目录 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx skills import

# 预览而不更改任何内容
sbx skills import --dry-run
```
