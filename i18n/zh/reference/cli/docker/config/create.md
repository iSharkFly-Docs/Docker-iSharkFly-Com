---
title: docker config create
description: 从文件或标准输入创建配置
---

# docker config create

**描述：** 从文件或标准输入创建配置

**用法：** `docker config create [OPTIONS] CONFIG file|-`

**编排器：** Swarm

## 描述

使用标准输入或从文件为配置内容创建配置。

有关使用配置的详细信息，请参阅[使用 Docker 配置存储配置数据](/engine/swarm/configs)。

> [!NOTE]
> 这是一个集群管理命令，必须在 Swarm 管理节点上执行。要了解管理节点和工作节点，请参阅文档中的
> [Swarm 模式章节](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-l`, `--label` |  | 配置标签 |
| `--template-driver` |  | API 1.37+ 模板驱动程序 |

## 示例

### 创建配置

```console
$ printf <config> | docker config create my_config -

onakdyv307se2tl7nl20anokv

$ docker config ls

ID                          NAME                CREATED             UPDATED
onakdyv307se2tl7nl20anokv   my_config           6 seconds ago       6 seconds ago
```

### 使用文件创建配置

```console
$ docker config create my_config ./config.json

dg426haahpi5ezmkkj5kyl3sn

$ docker config ls

ID                          NAME                CREATED             UPDATED
dg426haahpi5ezmkkj5kyl3sn   my_config           7 seconds ago       7 seconds ago
```

### 使用标签创建配置 (-l, --label) {#label}

```console
$ docker config create \
    --label env=dev \
    --label rev=20170324 \
    my_config ./config.json

eo7jnzguqgtpdah3cm5srfb97
```

```console
$ docker config inspect my_config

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
