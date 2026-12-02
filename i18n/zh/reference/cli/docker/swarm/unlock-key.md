---
title: docker swarm unlock-key
description: 管理解锁密钥
---

# docker swarm unlock-key

**描述：** 管理解锁密钥

**用法：** `docker swarm unlock-key [OPTIONS]`

**编排器：** Swarm

## 描述

解锁密钥是在管理节点的 Docker 守护进程重启后解锁管理节点所需的密钥。这些密钥仅在为 Swarm 启用自动锁定功能时使用。

您可以使用 `swarm unlock-key` 查看或轮换解锁密钥。要查看密钥，请在不带任何参数的情况下运行 `docker swarm unlock-key` 命令：

> [!NOTE]
> 这是一个集群管理命令，必须在 Swarm 管理节点上执行。要了解管理节点和工作节点的相关信息，请参阅文档中的
> [Swarm 模式部分](/engine/swarm/)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-q`, `--quiet` |  | 仅显示令牌 |
| `--rotate` |  | 轮换解锁密钥 |

## 示例

```console
$ docker swarm unlock-key

To unlock a swarm manager after it restarts, run the `docker swarm unlock`
command and provide the following key:

    SWMKEY-1-aabbccdd00112233aabbccdd00112233aabbccdd00112233aa-aabbccdd00112233...

Remember to store this key in a password manager, since without it you
will not be able to restart the manager.
```

使用 `--rotate` 标志将解锁密钥轮换为新的随机生成的密钥：

```console
$ docker swarm unlock-key --rotate

Successfully rotated manager unlock key.

To unlock a swarm manager after it restarts, run the `docker swarm unlock`
command and provide the following key:

    SWMKEY-1-aabbccdd00112233aabbccdd00112233aabbccdd00112233aa-aabbccdd00112233...

Remember to store this key in a password manager, since without it you
will not be able to restart the manager.
```

`-q`（或 `--quiet`）标志仅打印密钥：

```console
$ docker swarm unlock-key -q

SWMKEY-1-aabbccdd00112233aabbccdd00112233aabbccdd00112233aa-aabbccdd00112233...
```

### `--rotate` {#rotate}

此标志轮换解锁密钥，用新的随机生成的密钥替换它。旧的解锁密钥将不再被接受。

### `--quiet` {#quiet}

仅打印解锁密钥，不显示说明。
