---
title: 配置日志驱动程序
description: 了解如何为 Docker 守护进程配置日志驱动程序
---

# 配置日志驱动程序

Docker 包含多种日志记录机制，帮助您从运行的容器和服务中获取信息。这些机制称为日志驱动程序。每个 Docker 守护进程都有一个默认的日志驱动程序，每个容器都会使用它，除非您将其配置为使用不同的日志驱动程序（简称日志驱动）。

默认情况下，Docker 使用 [`json-file` 日志驱动程序](/engine/logging/drivers/json-file)，它在内部将容器日志缓存为 JSON。除了使用 Docker 自带的日志驱动程序外，您还可以实现和使用[日志驱动程序插件](/engine/logging/plugins)。

> [!TIP]
>
> 使用 `local` 日志驱动程序来防止磁盘耗尽。默认情况下，不执行日志轮换。因此，默认的 [`json-file` 日志驱动程序](/engine/logging/drivers/json-file)存储的日志文件可能会占用大量磁盘空间，对于生成大量输出的容器来说，这可能导致磁盘空间耗尽。
>
> Docker 保留 json-file 日志驱动程序（不进行日志轮换）作为默认设置，以保持与旧版本 Docker 的向后兼容性，以及在 Docker 用作 Kubernetes 运行时的情况下。
>
> 对于其他情况，建议使用 `local` 日志驱动程序，因为它默认执行日志轮换，并使用更高效的文件格式。请参阅下面的[配置默认日志驱动程序](#configure-the-default-logging-driver)部分，了解如何将 `local` 日志驱动程序配置为默认驱动程序，以及 [local 文件日志驱动程序](/engine/logging/drivers/local)页面了解有关 `local` 日志驱动程序的更多详细信息。

## 配置默认日志驱动程序

要将 Docker 守护进程配置为默认使用特定的日志驱动程序，请在 `daemon.json` 配置文件中将 `log-driver` 的值设置为日志驱动程序的名称。有关详细信息，请参阅 [`dockerd` 参考手册](/reference/cli/dockerd#daemon-configuration-file)中的"守护进程配置文件"部分。

默认的日志驱动程序是 `json-file`。以下示例将默认日志驱动程序设置为 [`local` 日志驱动程序](/engine/logging/drivers/local)：

```json
{
  "log-driver": "local"
}
```

如果日志驱动程序具有可配置的选项，您可以在 `daemon.json` 文件中将它们设置为 JSON 对象，键为 `log-opts`。以下示例在 `json-file` 日志驱动程序上设置四个可配置选项：

```json
{
  "log-driver": "json-file",
  "log-opts": {
    "max-size": "10m",
    "max-file": "3",
    "labels": "production_status",
    "env": "os,customer"
  }
}
```

在使用 `systemd` 的 Linux 系统上重启 Docker Engine：

```console
$ sudo systemctl restart docker
```

如果您使用 Docker Desktop，请使用 Docker Desktop CLI 重启：

```console
$ docker desktop restart
```

更改在重启后对新创建的容器生效。现有容器不会自动使用新的日志配置。

> [!NOTE]
>
> `daemon.json` 配置文件中的 `log-opts` 配置选项必须作为字符串提供。布尔值和数值（如上面示例中的 `max-file` 值）因此必须用引号（`"`）括起来。

如果您不指定日志驱动程序，默认值为 `json-file`。要查找 Docker 守护进程的当前默认日志驱动程序，请运行 `docker info` 并搜索 `Logging Driver`。您可以在 Linux、macOS 或 Windows 上的 PowerShell 中使用以下命令：

```console
$ docker info --format '{{.LoggingDriver}}'

json-file
```

> [!NOTE]
>
> 在守护进程配置中更改默认日志驱动程序或日志驱动程序选项仅影响更改配置后创建的容器。现有容器保留它们创建时使用的日志驱动程序选项。要更新容器的日志驱动程序，必须使用所需选项重新创建容器。请参阅下面的[为容器配置日志驱动程序](#configure-the-logging-driver-for-a-container)部分，了解如何查找容器的日志驱动程序配置。

## 为容器配置日志驱动程序

启动容器时，您可以使用 `--log-driver` 标志将其配置为使用与 Docker 守护进程默认不同的日志驱动程序。如果日志驱动程序具有可配置的选项，您可以使用一个或多个 `--log-opt <NAME>=<VALUE>` 标志实例来设置它们。即使容器使用默认日志驱动程序，它也可以使用不同的可配置选项。

以下示例使用 `none` 日志驱动程序启动 Alpine 容器。

```console
$ docker run -it --log-driver none alpine ash
```

要查找正在运行的容器的当前日志驱动程序，如果守护进程使用 `json-file` 日志驱动程序，请运行以下 `docker inspect` 命令，将 `<CONTAINER>` 替换为容器名称或 ID：

```console
$ docker inspect -f '{{.HostConfig.LogConfig.Type}}' <CONTAINER>

json-file
```

## 配置从容器到日志驱动程序的日志消息传递模式

Docker 提供两种模式来将消息从容器传递到日志驱动程序：

- （默认）从容器到驱动程序的直接阻塞传递
- 非阻塞传递，将日志消息存储在每个容器的中间缓冲区中，供驱动程序使用

`non-blocking` 消息传递模式可防止应用程序因日志记录背压而阻塞。当 STDERR 或 STDOUT 流阻塞时，应用程序可能会以意外方式失败。

> [!WARNING]
>
> 当缓冲区已满时，新消息将不会入队。丢弃消息通常比阻塞应用程序的日志写入进程更可取。

`mode` 日志选项控制是使用 `blocking`（默认）还是 `non-blocking` 消息传递。

`max-buffer-size` 控制当 `mode` 设置为 `non-blocking` 时用于中间消息存储的缓冲区大小。默认值为 `1m`，表示 1 MB（100 万字节）。有关允许的格式字符串，请参阅 [`go-units` 包中的 `FromHumanSize()` 函数](https://pkg.go.dev/github.com/docker/go-units#FromHumanSize)，一些示例包括 `1KiB` 表示 1024 字节，`2g` 表示 20 亿字节。

以下示例以非阻塞模式和 4 兆字节缓冲区启动 Alpine 容器并输出日志：

```console
$ docker run -it --log-opt mode=non-blocking --log-opt max-buffer-size=4m alpine ping 127.0.0.1
```

### 在日志驱动程序中使用环境变量或标签

某些日志驱动程序会将容器的 `--env|-e` 或 `--label` 标志的值添加到容器的日志中。此示例使用 Docker 守护进程的默认日志驱动程序（在以下示例中为 `json-file`）启动容器，但设置环境变量 `os=ubuntu`。

```console
$ docker run -dit --label production_status=testing -e os=ubuntu alpine sh
```

如果日志驱动程序支持，这会向日志输出添加其他字段。以下输出由 `json-file` 日志驱动程序生成：

```json
"attrs":{"production_status":"testing","os":"ubuntu"}
```

## 支持的日志驱动程序

支持以下日志驱动程序。请参阅每个驱动程序文档的链接以了解其可配置选项（如果适用）。如果您使用[日志驱动程序插件](/engine/logging/plugins)，您可能会看到更多选项。

| 驱动程序                                | 描述                                                                                                 |
| :------------------------------------ | :---------------------------------------------------------------------------------------------------------- |
| `none`                                | 容器没有可用的日志，`docker logs` 不返回任何输出。                       |
| [`local`](/engine/logging/drivers/local)           | 日志以自定义格式存储，旨在最小化开销。                                           |
| [`json-file`](/engine/logging/drivers/json-file)   | 日志格式化为 JSON。Docker 的默认日志驱动程序。                                      |
| [`syslog`](/engine/logging/drivers/syslog)         | 将日志消息写入 `syslog` 设施。`syslog` 守护进程必须在主机上运行。  |
| [`journald`](/engine/logging/drivers/journald)     | 将日志消息写入 `journald`。`journald` 守护进程必须在主机上运行。               |
| [`gelf`](/engine/logging/drivers/gelf)             | 将日志消息写入 Graylog 扩展日志格式（GELF）端点，如 Graylog 或 Logstash。           |
| [`fluentd`](/engine/logging/drivers/fluentd)       | 将日志消息写入 `fluentd`（转发输入）。`fluentd` 守护进程必须在主机上运行。 |
| [`awslogs`](/engine/logging/drivers/awslogs)       | 将日志消息写入 Amazon CloudWatch Logs。                                                              |
| [`splunk`](/engine/logging/drivers/splunk)         | 使用 HTTP Event Collector 将日志消息写入 `splunk`。                                             |
| [`etwlogs`](/engine/logging/drivers/etwlogs)       | 将日志消息写入 Windows 事件跟踪（ETW）事件。仅在 Windows 平台上可用。         |
| [`gcplogs`](/engine/logging/drivers/gcplogs)       | 将日志消息写入 Google Cloud Platform（GCP）Logging。                                                 |

## 日志驱动程序的限制

- 读取日志信息需要解压缩轮换的日志文件，这会导致磁盘使用临时增加（直到读取轮换文件中的日志条目），以及在解压缩时增加 CPU 使用率。
- Docker 数据目录所在主机存储的容量决定了日志文件信息的最大大小。
