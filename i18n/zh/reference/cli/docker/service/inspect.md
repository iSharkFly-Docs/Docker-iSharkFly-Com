---
title: docker service inspect
description: 显示一个或多个服务的详细信息
---

# docker service inspect

**描述:** 显示一个或多个服务的详细信息

**用法:** `docker service inspect [OPTIONS] SERVICE [SERVICE...]`

**编排器:** Swarm

## 描述

检查指定的服务。

默认情况下,这会以 JSON 数组的形式呈现所有结果。如果指定了格式,将为每个结果执行给定的模板。

Go 的 [text/template](https://pkg.go.dev/text/template) 包描述了格式的所有详细信息。

> [!NOTE]
> 这是一个集群管理命令,必须在 swarm 管理节点上执行。要了解管理节点和工作节点,请参阅文档中的
> [Swarm 模式章节](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--format` |  | 使用自定义模板格式化输出:<br>'json':             以 JSON 格式打印<br>'TEMPLATE':         使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息,请参阅 https://docs.docker.com/go/formatting/ |
| `--pretty` |  | 以人类友好的格式打印信息 |

## 示例

### 按名称或 ID 检查服务

您可以通过服务的*名称*或 *ID* 来检查服务

例如,给定以下服务;

```console
$ docker service ls
ID            NAME   MODE        REPLICAS  IMAGE
dmu1ept4cxcf  redis  replicated  3/3       redis:7.4.1
```

`docker service inspect redis` 和 `docker service inspect dmu1ept4cxcf` 都会产生相同的结果:

```console
$ docker service inspect redis
```

输出采用 JSON 格式,例如:

```json
[
  {
    "ID": "dmu1ept4cxcfe8k8lhtux3ro3",
    "Version": {
      "Index": 12
    },
    "CreatedAt": "2016-06-17T18:44:02.558012087Z",
    "UpdatedAt": "2016-06-17T18:44:02.558012087Z",
    "Spec": {
      "Name": "redis",
      "TaskTemplate": {
        "ContainerSpec": {
          "Image": "redis:7.4.1"
        },
        "Resources": {
          "Limits": {},
          "Reservations": {}
        },
        "RestartPolicy": {
          "Condition": "any",
          "MaxAttempts": 0
        },
        "Placement": {}
      },
      "Mode": {
        "Replicated": {
          "Replicas": 1
        }
      },
      "UpdateConfig": {},
      "EndpointSpec": {
        "Mode": "vip"
      }
    },
    "Endpoint": {
      "Spec": {}
    }
  }
]
```

```console
$ docker service inspect dmu1ept4cxcf

[
  {
    "ID": "dmu1ept4cxcfe8k8lhtux3ro3",
    "Version": {
      "Index": 12
    },
    ...
  }
]
```

### 格式化 (--pretty) {#pretty}

您可以使用 `--pretty` 选项以人类可读的格式打印检查输出,而不是默认的 JSON 输出:

```console
$ docker service inspect --pretty frontend

ID:     c8wgl7q4ndfd52ni6qftkvnnp
Name:   frontend
Labels:
 - org.example.projectname=demo-app
Service Mode:   REPLICATED
 Replicas:      5
Placement:
UpdateConfig:
 Parallelism:   0
 On failure:    pause
 Max failure ratio: 0
ContainerSpec:
 Image:     nginx:alpine
Resources:
Networks:   net1
Endpoint Mode:  vip
Ports:
 PublishedPort = 4443
  Protocol = tcp
  TargetPort = 443
  PublishMode = ingress
```

您也可以使用 `--format pretty` 获得相同的效果。

### 格式化输出 (--format) {#format}

您可以使用 --format 选项获取有关服务的特定信息。`--format` 选项可用于获取有关服务的特定信息。例如,以下命令输出 "redis" 服务的副本数。

```console
$ docker service inspect --format='{{.Spec.Mode.Replicated.Replicas}}' redis

10
```
