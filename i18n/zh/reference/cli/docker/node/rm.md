---
title: docker node rm
description: 从 Swarm 中移除一个或多个节点
---

# docker node rm

**描述：** 从 Swarm 中移除一个或多个节点

**用法：** `docker node rm [OPTIONS] NODE [NODE...]`

**别名：** `docker node remove`

**编排器：** Swarm

## 描述

从 Swarm 中移除指定的节点。

> [!NOTE]
> 这是一个集群管理命令，必须在 Swarm 管理节点上执行。要了解管理节点和工作节点，请参阅文档中的 [Swarm 模式章节](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 强制从 Swarm 中移除节点 |

## 示例

### 从 Swarm 中移除已停止的节点

```console
$ docker node rm swarm-node-02

Node swarm-node-02 removed from swarm
```

### 尝试从 Swarm 中移除正在运行的节点

从 Swarm 中移除指定的节点，但只有在节点处于关闭状态时才能移除。如果您尝试移除活动节点，将收到错误：

```console
$ docker node rm swarm-node-03

Error response from daemon: rpc error: code = 9 desc = node swarm-node-03 is not
down and can't be removed
```

### 强制从 Swarm 中移除不可访问的节点 (--force) {#force}

如果您失去了对工作节点的访问权限，或者因为节点已被入侵或行为异常而需要关闭它，您可以使用 `--force` 选项。这可能会导致临时错误或中断，具体取决于节点上运行的任务类型。

```console
$ docker node rm --force swarm-node-03

Node swarm-node-03 removed from swarm
```

在从 Swarm 中移除管理节点之前，必须先将其降级为工作节点（使用 `docker node demote`）。
