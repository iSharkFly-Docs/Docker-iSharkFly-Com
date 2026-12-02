---
title: Configs 顶级元素
description: 使用 Docker Compose 中的 configs 元素管理和共享配置数据。
---

# Configs 顶级元素

Configs 让服务能够调整其行为而无需重新构建 Docker 镜像。与卷一样,configs 以文件形式挂载到容器的文件系统中。在 Linux 容器中,挂载点的默认位置是 `/<config-name>`,在 Windows 容器中是 `C:\<config-name>`。

服务只能在 `services` 顶级元素内通过 [`configs`](/reference/compose-file/container-spec#configs) 属性明确授权时才能访问 configs。

默认情况下,config:
- 由运行容器命令的用户拥有,但可以通过服务配置覆盖。
- 具有全局可读权限(模式 0444),除非服务配置覆盖此设置。

顶级 `configs` 声明定义或引用授予 Compose 应用程序中服务的配置数据。config 的来源可以是 `file`、`environment`、`content` 或 `external`。

- `file`: 使用指定路径上的文件内容创建 config。
- `environment`: 使用环境变量的值创建 config 内容。在 Docker Compose 版本 [2.23.1](https://github.com/docker/compose/releases/tag/v2.23.1) 中引入。
- `content`: 使用内联值创建内容。在 Docker Compose 版本 [2.23.1](https://github.com/docker/compose/releases/tag/v2.23.1) 中引入。
- `external`: 如果设置为 true,`external` 指定此 config 已经创建。Compose 不会尝试创建它,如果不存在则会出错。
- `name`: 要在容器引擎中查找的 config 对象的名称。此字段可用于引用包含特殊字符的 configs。该名称按原样使用,**不会**使用项目名称作为作用域。

## 示例 1

当部署应用程序时,通过将 `httpd.conf` 的内容注册为配置数据来创建 `<project_name>_http_config`。

```yml
configs:
  http_config:
    file: ./httpd.conf
```

或者,可以将 `http_config` 声明为 external。Compose 查找 `http_config` 以将配置数据公开给相关服务。

```yml
configs:
  http_config:
    external: true
```

## 示例 2

外部 configs 查找也可以通过指定 `name` 使用不同的键。

以下示例修改了前一个示例,使用参数 `HTTP_CONFIG_KEY` 查找 config。实际的查找键在部署时通过变量的[插值](/reference/compose-file/interpolation)设置,但作为硬编码 ID `http_config` 公开给容器。

```yml
configs:
  http_config:
    external: true
    name: "${HTTP_CONFIG_KEY}"
```

## 示例 3

当部署应用程序时,通过将内联内容注册为配置数据来创建 `<project_name>_app_config`。这意味着 Compose 在创建 config 时会推断变量,从而允许您根据服务配置调整内容:

```yml
configs:
  app_config:
    content: |
      debug=${DEBUG}
      spring.application.admin.enabled=${DEBUG}
      spring.application.name=${COMPOSE_PROJECT_NAME}
```

## 示例 4

当部署应用程序时,使用环境变量的值作为配置数据创建 `<project_name>_simple_config`。这对于不需要插值的简单配置值很有用:

```yml
configs:
  simple_config:
    environment: "SIMPLE_CONFIG_VALUE"
```

如果 `external` 设置为 `true`,除了 `name` 之外的所有其他属性都不相关。如果 Compose 检测到任何其他属性,它会将 Compose 文件拒绝为无效。
