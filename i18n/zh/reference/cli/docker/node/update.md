---
title: docker node update
description: 更新节点
---

# docker node update

**描述：** 更新节点

**用法：** `docker node update [OPTIONS] NODE`

**编排器：** Swarm

## 描述

更新节点的元数据，例如其可用性、标签或角色。

> [!NOTE]
> 这是一个集群管理命令，必须在 Swarm 管理节点上执行。要了解管理节点和工作节点，请参阅文档中的 [Swarm 模式章节](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--availability` |  | 节点的可用性（`active`、`pause`、`drain`） |
| `--label-add` |  | 添加或更新节点标签（`key=value`） |
| `--label-rm` |  | 移除节点标签（如果存在） |
| `--role` |  | 节点的角色（`worker`、`manager`） |

## 示例

### 向节点添加标签元数据 (--label-add) {#label-add}

使用节点标签向 Swarm 节点添加元数据。您可以将节点标签指定为带有空值的键：

```bash
$ docker node update --label-add foo worker1
```

要向节点添加多个标签，请为每个标签传递 `--label-add` 标志：

```console
$ docker node update --label-add foo --label-add bar worker1
```

当您[创建服务](/reference/cli/docker/service/create)时，可以使用节点标签作为约束。约束限制调度程序部署服务任务的节点。

例如，要添加 `type` 标签来标识调度程序应该在其上部署消息队列服务任务的节点：

```bash
$ docker node update --label-add type=queue worker1
```

使用 `docker node update` 为节点设置的标签仅适用于 Swarm 内的节点实体。不要将它们与用于 [dockerd](/reference/cli/dockerd) 的 docker 守护进程标签混淆。

有关标签的更多信息，请参阅[应用自定义元数据](https://docs.docker.com/engine/userguide/labels-custom-metadata/)。
