---
title: docker config inspect
description: 显示一个或多个配置的详细信息
---

# docker config inspect

**描述：** 显示一个或多个配置的详细信息

**用法：** `docker config inspect [OPTIONS] CONFIG [CONFIG...]`

**编排器：** Swarm

## 描述

检查指定的配置。

默认情况下，这会将所有结果以 JSON 数组的形式呈现。如果指定了格式，将对每个结果执行给定的模板。

Go 的 [text/template](https://pkg.go.dev/text/template) 包描述了格式的所有详细信息。

有关使用配置的详细信息，请参阅[使用 Docker 配置存储配置数据](/engine/swarm/configs)。

> [!NOTE]
> 这是一个集群管理命令，必须在 Swarm 管理节点上执行。要了解管理节点和工作节点，请参阅文档中的
> [Swarm 模式章节](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--format` |  | 使用自定义模板格式化输出：<br>'json':             以 JSON 格式打印<br>'TEMPLATE':         使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
| `--pretty` |  | 以人类友好的格式打印信息 |

## 示例

### 按名称或 ID 检查配置

您可以通过*名称*或 *ID* 检查配置。

例如，给定以下配置：

```console
$ docker config ls

ID                          NAME                CREATED             UPDATED
eo7jnzguqgtpdah3cm5srfb97   my_config           3 minutes ago       3 minutes ago
```

```console
$ docker config inspect config.json
```

输出为 JSON 格式，例如：

```json
[
  {
    "ID": "eo7jnzguqgtpdah3cm5srfb97",
    "Version": {
      "Index": 17
    },
    "CreatedAt": "2017-03-24T08:15:09.735271783Z",
    "UpdatedAt": "2017-03-24T08:15:09.735271783Z",
    "Spec": {
      "Name": "my_config",
      "Labels": {
        "env": "dev",
        "rev": "20170324"
      },
      "Data": "aGVsbG8K"
    }
  }
]
```

### 格式化输出 (--format) {#format}

您可以使用 --format 选项获取有关配置的特定信息。以下示例命令输出配置的创建时间。

```console
$ docker config inspect --format='{{.CreatedAt}}' eo7jnzguqgtpdah3cm5srfb97

2017-03-24 08:15:09.735271783 +0000 UTC
```
