---
title: docker stack ls
description: 列出堆栈
---

# docker stack ls

**描述：** 列出堆栈

**用法：** `docker stack ls [OPTIONS]`

**别名：** `docker stack list`

**编排器：** Swarm

## 描述

列出堆栈。

> [!NOTE]
> 这是一个集群管理命令，必须在 swarm 管理节点上执行。要了解管理节点和工作节点，请参阅文档中的 [Swarm 模式部分](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 使用自定义模板格式化输出：<br>'table':            以带列标题的表格格式打印输出（默认）<br>'table TEMPLATE':   使用给定的 Go 模板以表格格式打印输出<br>'json':             以 JSON 格式打印<br>'TEMPLATE':         使用给定的 Go 模板打印输出。<br>有关使用模板格式化输出的更多信息，请参阅 https://docs.docker.com/go/formatting/ |

## 示例

以下命令显示所有堆栈和一些附加信息：

```console
$ docker stack ls

ID                 SERVICES            ORCHESTRATOR
myapp              2                   Kubernetes
vossibility-stack  6                   Swarm
```

### 格式化输出（--format） {#format}

格式化选项（`--format`）使用 Go 模板美化打印堆栈。

Go 模板的有效占位符如下所示：

| 占位符     | 描述        |
|-----------------|--------------------|
| `.Name`         | 堆栈名称         |
| `.Services`     | 服务数量 |
| `.Orchestrator` | 编排器名称  |
| `.Namespace`    | 命名空间          |

使用 `--format` 选项时，`stack ls` 命令将按照模板声明的方式准确输出数据，或者在使用 `table` 指令时，也包含列标题。

以下示例使用不带标题的模板，并为所有堆栈输出以冒号（`:`）分隔的 `Name` 和 `Services` 条目：

```console
$ docker stack ls --format "{{.Name}}: {{.Services}}"
web-server: 1
web-cache: 4
```

要以 JSON 格式列出所有堆栈，请使用 `json` 指令：

```console
$ docker stack ls --format json
{"Name":"myapp","Namespace":"","Orchestrator":"Swarm","Services":"3"}
```
