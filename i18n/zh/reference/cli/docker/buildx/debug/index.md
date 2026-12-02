---
title: docker buildx debug
description: 启动调试器
---

# docker buildx debug

**描述：** 启动调试器

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为它们的功能或设计可能会在版本之间更改而不发出警告，或者可能在未来版本中完全删除。

## 描述

启动调试器

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--invoke` |  | **实验性 (CLI)** 使用执行指定命令启动监视器 |
| `--on` | `error` | **实验性 (CLI)** 何时启动监视器（[always, error]） |

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker buildx debug build`](/reference/cli/docker/buildx/debug/build) | 启动构建 |
