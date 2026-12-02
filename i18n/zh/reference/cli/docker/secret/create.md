---
title: docker secret create
description: 从文件或 STDIN 作为内容创建密钥
---

# docker secret create

**描述：** 从文件或 STDIN 作为内容创建密钥

**用法：** `docker secret create [OPTIONS] SECRET [file|-]`

**编排器：** Swarm

## 描述

使用标准输入或从文件创建密钥内容的密钥。

有关使用密钥的详细信息，请参阅[使用 Docker 密钥管理敏感数据](/engine/swarm/secrets)。

> [!NOTE]
> 这是一个集群管理命令，必须在 swarm
> 管理节点上执行。要了解管理者和工作者，请参阅
> 文档中的 [Swarm 模式部分](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-d`, `--driver` |  | API 1.31+ 密钥驱动程序 |
| `-l`, `--label` |  | 密钥标签 |
| `--template-driver` |  | API 1.37+ 模板驱动程序 |

## 示例

### 创建密钥

```console
$ printf "my super secret password" | docker secret create my_secret -

onakdyv307se2tl7nl20anokv

$ docker secret ls

ID                          NAME                CREATED             UPDATED
onakdyv307se2tl7nl20anokv   my_secret           6 seconds ago       6 seconds ago
```

### 使用文件创建密钥

```console
$ docker secret create my_secret ./secret.json

dg426haahpi5ezmkkj5kyl3sn

$ docker secret ls

ID                          NAME                CREATED             UPDATED
dg426haahpi5ezmkkj5kyl3sn   my_secret           7 seconds ago       7 seconds ago
```

### 使用标签创建密钥 (--label) {#label}

```console
$ docker secret create \
  --label env=dev \
  --label rev=20170324 \
  my_secret ./secret.json

eo7jnzguqgtpdah3cm5srfb97
```

```console
$ docker secret inspect my_secret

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
