---
title: docker stack deploy
description: 部署新栈或更新现有栈
---

# docker stack deploy

**描述：** 部署新栈或更新现有栈

**用法：** `docker stack deploy [OPTIONS] STACK`

**别名：** `docker stack up`

**编排器：** Swarm

## 描述

在 swarm 上从 `compose` 文件创建和更新栈。

> [!NOTE]
> 这是一个集群管理命令，必须在 swarm 管理节点上执行。要了解管理节点和工作节点的相关信息，请参阅文档中的 [Swarm 模式部分](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-c`, `--compose-file` |  | API 1.25+ Compose 文件的路径，或使用 `-` 从标准输入读取 |
| `-d`, `--detach` | `true` | 立即退出而不是等待栈服务收敛 |
| `--prune` |  | API 1.27+ 修剪不再被引用的服务 |
| `-q`, `--quiet` |  | 抑制进度输出 |
| `--resolve-image` | `always` | API 1.30+ 查询注册表以解析镜像摘要和支持的平台（`always`、`changed`、`never`） |
| `--with-registry-auth` |  | 将注册表认证详细信息发送到 Swarm 代理 |

## 示例

### Compose 文件（--compose-file） {#compose-file}

`deploy` 命令支持 Compose 文件版本 `3.0` 及以上。

```console
$ docker stack deploy --compose-file docker-compose.yml vossibility

Ignoring unsupported options: links

Creating network vossibility_vossibility
Creating network vossibility_default
Creating service vossibility_nsqd
Creating service vossibility_logstash
Creating service vossibility_elasticsearch
Creating service vossibility_kibana
Creating service vossibility_ghollector
Creating service vossibility_lookupd
```

Compose 文件也可以通过 `--compose-file -` 作为标准输入提供：

```console
$ cat docker-compose.yml | docker stack deploy --compose-file - vossibility

Ignoring unsupported options: links

Creating network vossibility_vossibility
Creating network vossibility_default
Creating service vossibility_nsqd
Creating service vossibility_logstash
Creating service vossibility_elasticsearch
Creating service vossibility_kibana
Creating service vossibility_ghollector
Creating service vossibility_lookupd
```

如果您的配置在多个 Compose 文件之间拆分，例如基础配置和特定于环境的覆盖，您可以提供多个 `--compose-file` 标志。

```console
$ docker stack deploy --compose-file docker-compose.yml -c docker-compose.prod.yml vossibility

Ignoring unsupported options: links

Creating network vossibility_vossibility
Creating network vossibility_default
Creating service vossibility_nsqd
Creating service vossibility_logstash
Creating service vossibility_elasticsearch
Creating service vossibility_kibana
Creating service vossibility_ghollector
Creating service vossibility_lookupd
```

您可以验证服务是否已正确创建：

```console
$ docker service ls

ID            NAME                               MODE        REPLICAS  IMAGE
29bv0vnlm903  vossibility_lookupd                replicated  1/1       nsqio/nsq@sha256:eeba05599f31eba418e96e71e0984c3dc96963ceb66924dd37a47bf7ce18a662
4awt47624qwh  vossibility_nsqd                   replicated  1/1       nsqio/nsq@sha256:eeba05599f31eba418e96e71e0984c3dc96963ceb66924dd37a47bf7ce18a662
4tjx9biia6fs  vossibility_elasticsearch          replicated  1/1       elasticsearch@sha256:12ac7c6af55d001f71800b83ba91a04f716e58d82e748fa6e5a7359eed2301aa
7563uuzr9eys  vossibility_kibana                 replicated  1/1       kibana@sha256:6995a2d25709a62694a937b8a529ff36da92ebee74bafd7bf00e6caf6db2eb03
9gc5m4met4he  vossibility_logstash               replicated  1/1       logstash@sha256:2dc8bddd1bb4a5a34e8ebaf73749f6413c101b2edef6617f2f7713926d2141fe
axqh55ipl40h  vossibility_vossibility-collector  replicated  1/1       icecrime/vossibility-collector@sha256:f03f2977203ba6253988c18d04061c5ec7aab46bca9dfd89a9a1fa4500989fba
```
