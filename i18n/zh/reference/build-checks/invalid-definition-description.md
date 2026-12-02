---
title: InvalidDefinitionDescription
description: "构建阶段或参数的注释应遵循格式: `# <arg/stage name> <description>`。如果这不是描述注释,请在指令和注释之间添加空行或注释。"
---

# InvalidDefinitionDescription

> [!NOTE]
> 此检查是实验性的,默认未启用。要启用它,请参阅
> [实验性检查](https://docs.docker.com/go/build-checks-experimental/)。

## 输出

```text
Comment for build stage or argument should follow the format: `# <arg/stage name> <description>`. If this is not intended to be a description comment, add an empty line or comment between the instruction and the comment.
```

## 描述

`docker build` 命令的 [`--call=outline`](/reference/cli/docker/buildx/build#call-outline) 和 [`--call=targets`](/reference/cli/docker/buildx/build#call-outline) 标志会打印构建目标和参数的描述。
描述是从紧接在 `FROM` 或 `ARG` 指令之前并以构建阶段或参数名称开头的 [Dockerfile 注释](/reference/cli/docker/buildx/build#descriptions)生成的。
例如:

```dockerfile
# build-cli builds the CLI binary
FROM alpine AS build-cli
# VERSION controls the version of the program
ARG VERSION=1
```

如果前面的注释不是描述,请在指令和前面的注释之间添加空行或注释。

## 示例

❌ 错误: `FROM` 命令前一行的非描述性注释。

```dockerfile
# a non-descriptive comment
FROM scratch AS base

# another non-descriptive comment
ARG VERSION=1
```

✅ 正确: 用空行分隔非描述性注释。

```dockerfile
# a non-descriptive comment

FROM scratch AS base

# another non-descriptive comment

ARG VERSION=1
```

✅ 正确: 描述 `ARG` 键和阶段的注释紧接在命令之前。

```dockerfile
# base is a stage for compiling source
FROM scratch AS base
# VERSION This is the version number.
ARG VERSION=1
```
