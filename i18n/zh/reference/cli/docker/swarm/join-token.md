---
title: docker swarm join-token
description: 管理加入令牌
---

# docker swarm join-token

**描述：** 管理加入令牌

**用法：** `docker swarm join-token [OPTIONS] (worker|manager)`

**编排器：** Swarm

## 描述

加入令牌是允许节点加入 swarm 的密钥。有两种不同的加入令牌可用，一种用于工作节点角色，一种用于管理节点角色。运行 [swarm join](/reference/cli/docker/swarm/join) 时，您可以使用 `--token` 标志传递令牌。节点仅在加入 swarm 时使用加入令牌。

> [!NOTE]
> 这是一个集群管理命令，必须在 swarm 管理节点上执行。要了解管理节点和工作节点的相关信息，请参阅文档中的
> [Swarm 模式部分](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-q`, `--quiet` |  | 仅显示令牌 |
| `--rotate` |  | 轮换加入令牌 |

## 示例

您可以使用 `swarm join-token` 查看或轮换加入令牌。

为方便起见，您可以将 `worker` 或 `manager` 作为参数传递给 `join-token`，以打印完整的 `docker swarm join` 命令，用于将新节点加入 swarm：

```console
$ docker swarm join-token worker

To add a worker to this swarm, run the following command:

    docker swarm join \
    --token SWMTKN-1-aabbccdd00112233aabbccdd00112233aabbccdd00112233aa-aabbccdd00112233... \
    172.17.0.2:2377

$ docker swarm join-token manager

To add a manager to this swarm, run the following command:

    docker swarm join \
    --token SWMTKN-1-aabbccdd00112233aabbccdd00112233aabbccdd00112233aa-aabbccdd00112233... \
    172.17.0.2:2377
```

使用 `--rotate` 标志为指定角色生成新的加入令牌：

```console
$ docker swarm join-token --rotate worker

Successfully rotated worker join token.

To add a worker to this swarm, run the following command:

    docker swarm join \
    --token SWMTKN-1-aabbccdd00112233aabbccdd00112233aabbccdd00112233aa-aabbccdd00112233... \
    172.17.0.2:2377
```

使用 `--rotate` 后，只有新令牌对于使用指定角色加入才有效。

`-q`（或 `--quiet`）标志仅打印令牌：

```console
$ docker swarm join-token -q worker

SWMTKN-1-aabbccdd00112233aabbccdd00112233aabbccdd00112233aa-aabbccdd00112233...
```

### `--rotate` {#rotate}

由于令牌允许新节点加入 Swarm，因此您应该保密。对管理节点令牌要特别小心，因为它们允许新的管理节点加入 Swarm。恶意管理节点有可能破坏 Swarm 的运行。

如果令牌被签入版本控制、被盗或节点被破坏，请轮换 Swarm 的加入令牌。您可能还希望定期轮换令牌，以确保任何未知的令牌泄漏不会允许恶意节点加入 Swarm。

要轮换加入令牌并打印新生成的令牌，请运行 `docker swarm join-token --rotate` 并传递角色：`manager` 或 `worker`。

轮换加入令牌意味着没有新节点能够使用旧令牌加入 Swarm。轮换不会影响 Swarm 中的现有节点，因为加入令牌仅用于授权新节点加入 Swarm。

### `--quiet` {#quiet}

仅打印令牌。不打印用于加入的完整命令。
