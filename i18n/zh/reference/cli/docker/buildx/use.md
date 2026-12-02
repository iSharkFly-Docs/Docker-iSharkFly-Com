---
title: docker buildx use
description: 设置当前构建器实例
---

# docker buildx use

**描述：** 设置当前构建器实例

**用法：** `docker buildx use [OPTIONS] NAME`

## 描述

切换当前构建器实例。在此命令之后调用的构建命令将在指定的构建器上运行。或者,可以使用上下文名称切换到该上下文的默认构建器。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--default` |  | 将构建器设置为当前上下文的默认构建器 |
| `--global` |  | 构建器在上下文更改时保持 |

## 示例

### 覆盖配置的构建器实例 (--builder) {#builder}

与 [`buildx --builder`](/reference/cli/docker/buildx/#builder) 相同。
