---
title: 锁定您的 Swarm 以保护其加密密钥
description: 自动锁定 Swarm 管理器以保护加密密钥
---

# 锁定您的 Swarm 以保护其加密密钥

swarm 管理器使用的 Raft 日志默认在磁盘上加密。这种静态加密可保护您的服务配置和数据免受获得访问加密 Raft 日志的攻击者的攻击。引入此功能的原因之一是为了支持 [Docker 密钥](/engine/swarm/secrets)功能。

当 Docker 重新启动时，用于加密 swarm 节点之间通信的 TLS 密钥和用于加密和解密磁盘上 Raft 日志的密钥都会加载到每个管理器节点的内存中。Docker 能够通过允许您获取这些密钥的所有权并要求手动解锁管理器来保护相互 TLS 加密密钥和用于加密和解密静态 Raft 日志的密钥。此功能称为自动锁定。

当 Docker 重新启动时，您必须首先使用 Docker 在锁定 swarm 时生成的密钥加密密钥[解锁 swarm](#unlock-a-swarm)。您可以随时轮换此密钥加密密钥。

> [!NOTE]
>
> 当新节点加入 swarm 时，您不需要解锁 swarm，因为密钥通过相互 TLS 传播到它。

## 在启用自动锁定的情况下初始化 Swarm

初始化新 swarm 时，您可以使用 `--autolock` 标志在 Docker 重新启动时启用 swarm 管理器节点的自动锁定。

```console
$ docker swarm init --autolock

Swarm initialized: current node (k1q27tfyx9rncpixhk69sa61v) is now a manager.

To add a worker to this swarm, run the following command:

    docker swarm join \
    --token SWMTKN-1-0j52ln6hxjpxk2wgk917abcnxywj3xed0y8vi1e5m9t3uttrtu-7bnxvvlz2mrcpfonjuztmtts9 \
    172.31.46.109:2377

To add a manager to this swarm, run 'docker swarm join-token manager' and follow the instructions.

To unlock a swarm manager after it restarts, run the `docker swarm unlock`
command and provide the following key:

    SWMKEY-1-WuYH/IX284+lRcXuoVf38viIDK3HJEKY13MIHX+tTt8
```

将密钥存储在安全的地方，例如密码管理器中。

当 Docker 重新启动时，您需要[解锁 swarm](#unlock-a-swarm)。锁定的 swarm 在您尝试启动或重新启动服务时会导致如下错误：

```console
$ sudo service docker restart

$ docker service ls

Error response from daemon: Swarm is encrypted and needs to be unlocked before it can be used. Use "docker swarm unlock" to unlock it.
```

## 在现有 swarm 上启用或禁用自动锁定

要在现有 swarm 上启用自动锁定，请将 `autolock` 标志设置为 `true`。

```console
$ docker swarm update --autolock=true

Swarm updated.
To unlock a swarm manager after it restarts, run the `docker swarm unlock`
command and provide the following key:

    SWMKEY-1-+MrE8NgAyKj5r3NcR4FiQMdgu+7W72urH0EZeSmP/0Y

Please remember to store this key in a password manager, since without it you
will not be able to restart the manager.
```

要禁用自动锁定，请将 `--autolock` 设置为 `false`。用于读取和写入 Raft 日志的相互 TLS 密钥和加密密钥未加密地存储在磁盘上。在未加密地静态存储加密密钥的风险与无需解锁每个管理器即可重新启动 swarm 的便利性之间存在权衡。

```console
$ docker swarm update --autolock=false
```

在禁用自动锁定后，将解锁密钥保留一小段时间，以防管理器在仍配置为使用旧密钥锁定时出现故障。

## 解锁 Swarm

要解锁锁定的 swarm，请使用 `docker swarm unlock`。

```console
$ docker swarm unlock

Please enter unlock key:
```

输入锁定 swarm 或轮换密钥时在命令输出中生成并显示的加密密钥，swarm 将解锁。

## 查看正在运行的 swarm 的当前解锁密钥

考虑这样一种情况：您的 swarm 按预期运行，然后管理器节点变得不可用。您对问题进行故障排除并使物理节点恢复在线，但您需要通过提供解锁密钥来解锁管理器以读取加密的凭据和 Raft 日志。

如果自节点离开 swarm 以来密钥未被轮换，并且您在 swarm 中有法定数量的功能管理器节点，则可以使用不带任何参数的 `docker swarm unlock-key` 查看当前的解锁密钥。

```console
$ docker swarm unlock-key

To unlock a swarm manager after it restarts, run the `docker swarm unlock`
command and provide the following key:

    SWMKEY-1-8jDgbUNlJtUe5P/lcr9IXGVxqZpZUXPzd+qzcGp4ZYA

Please remember to store this key in a password manager, since without it you
will not be able to restart the manager.
```

如果密钥在 swarm 节点变得不可用后被轮换，并且您没有先前密钥的记录，则可能需要强制管理器离开 swarm 并将其作为新管理器重新加入 swarm。

## 轮换解锁密钥

您应该定期轮换锁定的 swarm 的解锁密钥。

```console
$ docker swarm unlock-key --rotate

Successfully rotated manager unlock key.

To unlock a swarm manager after it restarts, run the `docker swarm unlock`
command and provide the following key:

    SWMKEY-1-8jDgbUNlJtUe5P/lcr9IXGVxqZpZUXPzd+qzcGp4ZYA

Please remember to store this key in a password manager, since without it you
will not be able to restart the manager.
```

> [!WARNING]
>
> 轮换解锁密钥时，请将旧密钥的记录保留几分钟，以便如果管理器在获得新密钥之前出现故障，仍可以使用旧密钥解锁它。
