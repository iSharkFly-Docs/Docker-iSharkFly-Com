---
title: docker swarm leave
description: 离开 swarm
---

# docker swarm leave

**描述：** 离开 swarm

**用法：** `docker swarm leave [OPTIONS]`

**编排器：** Swarm

## 描述

在工作节点上运行此命令时，该工作节点将离开 swarm。

您可以在管理节点上使用 `--force` 选项将其从 swarm 中移除。但是，这不会重新配置 swarm 以确保有足够的管理节点来维护 swarm 中的仲裁。从 swarm 中移除管理节点的安全方法是将其降级为工作节点，然后指示其离开仲裁而不使用 `--force`。仅在管理节点离开后不再使用 swarm 的情况下使用 `--force`，例如在单节点 swarm 中。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 强制此节点离开 swarm，忽略警告 |

## 示例

考虑以下从管理节点看到的 swarm：

```console
$ docker node ls

ID                           HOSTNAME  STATUS  AVAILABILITY  MANAGER STATUS
7ln70fl22uw2dvjn2ft53m3q5    worker2   Ready   Active
dkp8vy1dq1kxleu9g4u78tlag    worker1   Ready   Active
dvfxp4zseq4s0rih1selh0d20 *  manager1  Ready   Active        Leader
```

要移除 `worker2`，请在 `worker2` 本身上执行以下命令：

```console
$ docker swarm leave

Node left the default swarm.
```

该节点仍将出现在节点列表中，并标记为 `down`。它不再影响 swarm 操作，但长长的 `down` 节点列表会使节点列表混乱。要从列表中移除不活动的节点，请使用 [`node rm`](/reference/cli/docker/node/rm) 命令。
