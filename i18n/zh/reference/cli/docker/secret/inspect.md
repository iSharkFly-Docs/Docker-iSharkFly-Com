---
title: docker secret inspect
description: 显示一个或多个密钥的详细信息
---

# docker secret inspect

**描述：** 显示一个或多个密钥的详细信息

**用法：** `docker secret inspect [OPTIONS] SECRET [SECRET...]`

**编排器：** Swarm

## 描述

检查指定的密钥。

默认情况下，这会在 JSON 数组中呈现所有结果。如果指定了格式，
则将为每个结果执行给定的模板。

Go 的 [text/template](https://pkg.go.dev/text/template) 包
描述了格式的所有详细信息。

有关使用密钥的详细信息，请参阅[使用 Docker 密钥管理敏感数据](/engine/swarm/secrets)。

> [!NOTE]
> 这是一个集群管理命令，必须在 swarm
> 管理节点上执行。要了解管理者和工作者，请参阅
> 文档中的 [Swarm 模式部分](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--format` |  | 使用自定义模板格式化输出：<br>'json'：以 JSON 格式打印<br>'TEMPLATE'：使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |
| `--pretty` |  | 以人类友好的格式打印信息 |

## 示例

### 按名称或 ID 检查密钥

您可以按名称或 ID 检查密钥。

例如，给定以下密钥：

```console
$ docker secret ls

ID                          NAME                CREATED             UPDATED
eo7jnzguqgtpdah3cm5srfb97   my_secret           3 minutes ago       3 minutes ago
```

```console
$ docker secret inspect secret.json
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
      "Name": "my_secret",
      "Labels": {
        "env": "dev",
        "rev": "20170324"
      }
    }
  }
]
```

### 格式化输出 (--format) {#format}

您可以使用 `--format` 选项获取有关
密钥的特定信息。以下示例命令输出密钥的创建时间。

```console
$ docker secret inspect --format='{{.CreatedAt}}' eo7jnzguqgtpdah3cm5srfb97

2017-03-24 08:15:09.735271783 +0000 UTC
```
