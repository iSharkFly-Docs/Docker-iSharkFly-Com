---
title: Version 和 name 顶级元素
description: 了解何时以及是否设置 version 和 name 顶级元素
---

# Version 和 name 顶级元素

## Version 顶级元素(已过时)

> [!IMPORTANT]
>
> 顶级 `version` 属性由 Compose 规范定义,用于向后兼容。它仅供参考,如果使用,您将收到它已过时的警告消息。

Compose 始终使用最新的架构来验证 Compose 文件,无论 `version` 字段如何。

Compose 验证是否可以完全解析 Compose 文件。如果某些字段未知,通常是因为 Compose 文件是使用规范较新版本定义的字段编写的,您将收到警告消息。

## Name 顶级元素

顶级 `name` 属性由 Compose 规范定义,作为您未明确设置时要使用的项目名称。

Compose 提供了一种覆盖此名称的方法,并设置在未设置顶级 `name` 元素时要使用的默认项目名称。

每当项目名称由顶级 `name` 或某些自定义机制定义时,它就会作为 `COMPOSE_PROJECT_NAME` 公开用于[插值](/reference/compose-file/interpolation)和环境变量解析

```yml
name: myapp

services:
  foo:
    image: busybox
    command: echo "I'm running ${COMPOSE_PROJECT_NAME}"
```

有关命名 Compose 项目的其他方法的更多信息,请参阅[指定项目名称](/compose/how-tos/project-name)。
