---
title: Local 文件日志驱动
description: 了解如何在 Docker Engine 中使用 local 日志驱动
---

# Local 文件日志驱动

`local` 日志驱动从容器的 stdout/stderr 捕获输出并将它们写入内部存储,该存储针对性能和磁盘使用进行了优化。

默认情况下,`local` 驱动为每个容器保留 100MB 的日志消息,并使用自动压缩来减小磁盘上的大小。100MB 默认值基于每个文件 20M 的默认大小和此类文件数量的默认计数 5(考虑到日志轮转)。

> [!WARNING]
>
> `local` 日志驱动使用基于文件的存储。这些文件专门由 Docker 守护进程访问。使用外部工具与这些文件交互可能会干扰 Docker 的日志系统并导致意外行为,应避免这样做。

## 使用方法

要将 `local` 驱动用作默认日志驱动,请在 `daemon.json` 文件中将 `log-driver` 和 `log-opt` 键设置为适当的值。有关使用 `daemon.json` 配置 Docker 的更多信息,请参阅 [daemon.json](/reference/cli/dockerd#daemon-configuration-file)。

> [!NOTE]
>
> 如果您使用的是 Docker Desktop,请通过 Docker Desktop 仪表板编辑守护进程配置。打开 **设置** 并选择 **Docker Engine**。
> 有关详细信息,请参阅 [Docker Engine 设置](/desktop/settings-and-maintenance/settings#docker-engine)。

以下示例将日志驱动设置为 `local` 并设置 `max-size` 选项。

```json
{
  "log-driver": "local",
  "log-opts": {
    "max-size": "10m"
  }
}
```

重启 Docker 以使更改对新创建的容器生效。现有容器不会自动使用新的日志配置。

您可以通过在 `docker container create` 或 `docker run` 中使用 `--log-driver` 标志为特定容器设置日志驱动:

```console
$ docker run \
      --log-driver local --log-opt max-size=10m \
      alpine echo hello world
```

请注意,`local` 是 bash 保留关键字,因此您可能需要在脚本中用引号将其括起来。

### 选项

`local` 日志驱动支持以下日志选项:

| 选项     | 描述                                                                                                                                                   | 示例值              |
| :--------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------ | :------------------------- |
| `max-size` | 日志轮转前的最大大小。正整数加单位修饰符(`k`、`m` 或 `g`;不区分大小写)。默认为 20m。      | `--log-opt max-size=10m`   |
| `max-file` | 可以存在的最大日志文件数。如果轮转日志创建了多余的文件,则删除最旧的文件。正整数。默认为 5。 | `--log-opt max-file=3`     |
| `compress` | 切换轮转日志文件的压缩。默认启用。                                                                                                  | `--log-opt compress=false` |

### 示例

此示例启动一个 `alpine` 容器,该容器最多可以拥有 3 个日志文件,每个文件不超过 10 兆字节。

```console
$ docker run -it --log-driver local --log-opt max-size=10m --log-opt max-file=3 alpine ash
```
