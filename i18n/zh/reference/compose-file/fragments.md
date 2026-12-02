---
title: Fragments
description: 使用 YAML 锚点和片段重用配置
---

# Fragments

使用 Compose,您可以使用内置的 [YAML](https://www.yaml.org/spec/1.2/spec.html#id2765878) 功能使 Compose 文件更整洁、更高效。锚点和别名让您可以创建可重用的块。如果您开始发现跨多个服务的通用配置,这会很有用。拥有可重用的块可以最大限度地减少潜在的错误。

锚点使用 `&` 符号创建。该符号后跟一个别名。您可以稍后使用 `*` 符号和此别名来引用锚点后面的值。确保 `&` 和 `*` 字符与后面的别名之间没有空格。

您可以在单个 Compose 文件中使用多个锚点和别名。

## 示例 1

```yml
volumes:
  db-data: &default-volume
    driver: default
  metrics: *default-volume
```

在上面的示例中,基于 `db-data` 卷创建了一个 `default-volume` 锚点。它后来被别名 `*default-volume` 重用来定义 `metrics` 卷。

锚点解析发生在[变量插值](/reference/compose-file/interpolation)之前,因此变量不能用于设置锚点或别名。

## 示例 2

```yml
services:
  first:
    image: my-image:latest
    environment: &env
      - CONFIG_KEY
      - EXAMPLE_KEY
      - DEMO_VAR
  second:
    image: another-image:latest
    environment: *env
```

如果您有一个想要在多个服务中使用的锚点,请将其与[扩展](/reference/compose-file/extension)结合使用,使 Compose 文件更易于维护。

## 示例 3

您可能想要部分覆盖值。Compose 遵循 [YAML merge type](https://yaml.org/type/merge.html) 概述的规则。

在以下示例中,`metrics` 卷规范使用别名来避免重复,但覆盖 `name` 属性:

```yml
services:
  backend:
    image: example/database
    volumes:
      - db-data
      - metrics
volumes:
  db-data: &default-volume
    driver: default
    name: "data"
  metrics:
    <<: *default-volume
    name: "metrics"
```

## 示例 4

您还可以扩展锚点以添加其他值。

```yml
services:
  first:
    image: my-image:latest
    environment: &env
      FOO: BAR
      ZOT: QUIX
  second:
    image: another-image:latest
    environment:
      <<: *env
      YET_ANOTHER: VARIABLE
```

> [!NOTE]
>
> [YAML merge](https://yaml.org/type/merge.html) 仅适用于映射,不能用于序列。

在上面的示例中,环境变量必须使用 `FOO: BAR` 映射语法声明,而序列语法 `- FOO=BAR` 仅在不涉及片段时有效。
