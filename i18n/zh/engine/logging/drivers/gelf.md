---
title: Graylog Extended Format 日志驱动
description: 了解如何在 Docker Engine 中使用 Graylog Extended Format 日志驱动
---

# Graylog Extended Format 日志驱动

`gelf` 日志驱动是一种方便的格式，可被许多工具理解，例如 [Graylog](https://www.graylog.org/)、[Logstash](https://www.elastic.co/products/logstash) 和 [Fluentd](https://www.fluentd.org)。许多工具使用这种格式。

在 GELF 中，每条日志消息都是一个字典，包含以下字段：

- 版本
- 主机（首先发送消息的位置）
- 时间戳
- 消息的简短和详细版本
- 您自己配置的任何自定义字段

## 使用方法

要将 `gelf` 驱动用作默认日志驱动，请在 `daemon.json` 文件中将 `log-driver` 和 `log-opt` 键设置为适当的值。有关使用 `daemon.json` 配置 Docker 的更多信息，请参阅 [daemon.json](/reference/cli/dockerd#daemon-configuration-file)。

> [!NOTE]
>
> 如果您使用的是 Docker Desktop，请通过 Docker Desktop Dashboard 编辑守护进程配置。打开 **Settings** 并选择 **Docker Engine**。
> 有关详细信息，请参阅 [Docker Engine 设置](/desktop/settings-and-maintenance/settings#docker-engine)。

以下示例将日志驱动设置为 `gelf` 并设置 `gelf-address` 选项。

```json
{
  "log-driver": "gelf",
  "log-opts": {
    "gelf-address": "udp://1.2.3.4:12201"
  }
}
```

重启 Docker 以使更改生效。

> [!NOTE]
>
> `daemon.json` 配置文件中的 `log-opts` 配置选项必须作为字符串提供。布尔值和数值（例如 `gelf-tcp-max-reconnect` 的值）因此必须用引号 (`"`) 括起来。

您可以通过在使用 `docker container create` 或 `docker run` 时设置 `--log-driver` 标志为特定容器设置日志驱动：

```console
$ docker run \
      --log-driver gelf --log-opt gelf-address=udp://1.2.3.4:12201 \
      alpine echo hello world
```

### GELF 选项

`gelf` 日志驱动支持以下选项：

| 选项                     | 必需 | 描述                                                                                                                                                                                                                                                                         | 示例值                                      |
| :------------------------- | :------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------- |
| `gelf-address`             | 必需 | GELF 服务器的地址。`tcp` 和 `udp` 是唯一支持的 URI 指定符，您必须指定端口。                                                                                                                                                                 | `--log-opt gelf-address=udp://192.168.0.42:12201`  |
| `gelf-compression-type`    | 可选 | `仅限 UDP` GELF 驱动用于压缩每条日志消息的压缩类型。允许的值为 `gzip`、`zlib` 和 `none`。默认值为 `gzip`。请注意，启用压缩会导致过度的 CPU 使用，因此强烈建议将其设置为 `none`。            | `--log-opt gelf-compression-type=gzip`             |
| `gelf-compression-level`   | 可选 | `仅限 UDP` 当 `gzip` 或 `zlib` 是 `gelf-compression-type` 时的压缩级别。范围为 `-1` 到 `9`（BestCompression）的整数。默认值为 1（BestSpeed）。更高的级别在较低的速度下提供更多的压缩。`-1` 或 `0` 禁用压缩。 | `--log-opt gelf-compression-level=2`               |
| `gelf-tcp-max-reconnect`   | 可选 | `仅限 TCP` 连接断开时的最大重新连接尝试次数。正整数。默认值为 3。                                                                                                                                                                            | `--log-opt gelf-tcp-max-reconnect=3`               |
| `gelf-tcp-reconnect-delay` | 可选 | `仅限 TCP` 重新连接尝试之间等待的秒数。正整数。默认值为 1。                                                                                                                                                                     | `--log-opt gelf-tcp-reconnect-delay=1`             |
| `tag`                      | 可选 | 附加到 `gelf` 消息中 `APP-NAME` 的字符串。默认情况下，Docker 使用容器 ID 的前 12 个字符来标记日志消息。有关自定义日志标签格式的信息，请参阅 [log tag 选项文档](/engine/logging/log_tags)。                             | `--log-opt tag=mailer`                             |
| `labels`                   | 可选 | 在启动 Docker 守护进程时应用。此守护进程接受的与日志记录相关的标签的逗号分隔列表。在 `extra` 字段上添加额外的键，前缀为下划线（`_`）。用于高级 [log tag 选项](/engine/logging/log_tags)。                                        | `--log-opt labels=production_status,geo`           |
| `labels-regex`             | 可选 | 与 `labels` 类似且兼容。用于匹配与日志记录相关的标签的正则表达式。用于高级 [log tag 选项](/engine/logging/log_tags)。                                                                                                                                    | `--log-opt labels-regex=^(production_status\|geo)` |
| `env`                      | 可选 | 在启动 Docker 守护进程时应用。此守护进程接受的与日志记录相关的环境变量的逗号分隔列表。在 `extra` 字段上添加额外的键，前缀为下划线（`_`）。用于高级 [log tag 选项](/engine/logging/log_tags)。                         | `--log-opt env=os,customer`                        |
| `env-regex`                | 可选 | 与 `env` 类似且兼容。用于匹配与日志记录相关的环境变量的正则表达式。用于高级 [log tag 选项](/engine/logging/log_tags)。                                                                                                                        | `--log-opt env-regex=^(os\|customer)`              |

> [!NOTE]
>
> `gelf` 驱动不支持 TCP 连接的 TLS。发送到 TLS 保护输入的消息可能会静默失败。

### 示例

此示例配置容器以使用在 `192.168.0.42` 端口 `12201` 上运行的 GELF 服务器。

```console
$ docker run -dit \
    --log-driver=gelf \
    --log-opt gelf-address=udp://192.168.0.42:12201 \
    alpine sh
```
