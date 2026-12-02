---
title: UndefinedArgInFrom
description: FROM 命令必须使用已声明的 ARG
---

# UndefinedArgInFrom

## 输出

```text
FROM argument 'VARIANT' is not declared
```

## 描述

此规则警告您在 `FROM` 指令中使用未定义构建参数的情况。

在 `FROM` 指令中插值构建参数可以是为构建添加灵活性的好方法,并允许您传递覆盖阶段基础镜像的参数。例如,您可能使用构建参数来指定镜像标签:

```dockerfile
ARG ALPINE_VERSION=3.20

FROM alpine:${ALPINE_VERSION}
```

这使得可以通过指定构建参数来使用不同的 `alpine` 版本运行构建:

```console
$ docker buildx build --build-arg ALPINE_VERSION=edge .
```

此检查还尝试检测并警告 `FROM` 指令引用拼写错误的内置构建参数,如 `BUILDPLATFORM`。

## 示例

❌ 错误: `VARIANT` 构建参数未定义。

```dockerfile
FROM node:22${VARIANT} AS jsbuilder
```

✅ 正确: `VARIANT` 构建参数已定义。

```dockerfile
ARG VARIANT="-alpine3.20"
FROM node:22${VARIANT} AS jsbuilder
```
