---
title: UndefinedVar
description: 变量应在使用前定义
---

# UndefinedVar

## 输出

```text
Usage of undefined variable '$foo'
```

## 描述

此检查确保环境变量和构建参数在使用前正确声明。虽然未声明的变量可能不会导致即时的构建失败,但它们可能会导致构建过程中出现意外行为或错误。

此检查不会评估使用 [shell 形式](/reference/dockerfile#shell-form) 的 `RUN`、`CMD` 和 `ENTRYPOINT` 指令中的未定义变量。
这是因为当您使用 shell 形式时,变量由命令 shell 解析。

它还检测常见的错误,如变量名中的拼写错误。例如,在以下 Dockerfile 中:

```dockerfile
FROM alpine
ENV PATH=$PAHT:/app/bin
```

检查识别出 `$PAHT` 未定义,可能是 `$PATH` 的拼写错误:

```text
Usage of undefined variable '$PAHT' (did you mean $PATH?)
```

## 示例

❌ 错误: `$foo` 是未定义的构建参数。

```dockerfile
FROM alpine AS base
COPY $foo .
```

✅ 正确: 在尝试访问之前声明 `foo` 作为构建参数。

```dockerfile
FROM alpine AS base
ARG foo
COPY $foo .
```

❌ 错误: `$foo` 未定义。

```dockerfile
FROM alpine AS base
ARG VERSION=$foo
```

✅ 正确: 基础镜像定义了 `$PYTHON_VERSION`

```dockerfile
FROM python AS base
ARG VERSION=$PYTHON_VERSION
```
