---
title: Syslog 日志驱动
description: 了解如何在 Docker Engine 中使用 syslog 日志驱动
---

# Syslog 日志驱动

`syslog` 日志驱动将日志路由到 `syslog` 服务器。`syslog` 协议使用原始字符串作为日志消息,并支持有限的元数据集。syslog 消息必须以特定方式格式化才能有效。从有效消息中,接收器可以提取以下信息:

- 优先级:日志级别,例如 `debug`、`warning`、`error`、`info`。
- 时间戳:事件发生的时间。
- 主机名:事件发生的位置。
- 设施:记录消息的子系统,例如 `mail` 或 `kernel`。
- 进程名称和进程 ID (PID):生成日志的进程的名称和 ID。

该格式在 [RFC 5424](https://tools.ietf.org/html/rfc5424) 中定义,Docker 的 syslog 驱动按以下方式实现 [ABNF 参考](https://tools.ietf.org/html/rfc5424#section-6):

```text
                TIMESTAMP SP HOSTNAME SP APP-NAME SP PROCID SP MSGID
                    +          +             +           |        +
                    |          |             |           |        |
                    |          |             |           |        |
       +------------+          +----+        |           +----+   +---------+
       v                            v        v                v             v
2017-04-01T17:41:05.616647+08:00 a.vm {taskid:aa,version:} 1787791 {taskid:aa,version:}
```

## 使用方法

要将 `syslog` 驱动用作默认日志驱动,请在 `daemon.json` 文件中将 `log-driver` 和 `log-opt` 键设置为适当的值。有关使用 `daemon.json` 配置 Docker 的更多信息,请参阅 [daemon.json](/reference/cli/dockerd#daemon-configuration-file)。

> [!NOTE]
>
> 如果您使用的是 Docker Desktop,请通过 Docker Desktop 仪表板编辑守护进程配置。打开 **设置** 并选择 **Docker Engine**。
> 有关详细信息,请参阅 [Docker Engine 设置](/desktop/settings-and-maintenance/settings#docker-engine)。

以下示例将日志驱动设置为 `syslog` 并设置 `syslog-address` 选项。`syslog-address` 选项支持 UDP 和 TCP;此示例使用 UDP。

```json
{
  "log-driver": "syslog",
  "log-opts": {
    "syslog-address": "udp://1.2.3.4:1111"
  }
}
```

重启 Docker 以使更改生效。

> [!NOTE]
>
> `daemon.json` 配置文件中的 `log-opts` 配置选项必须作为字符串提供。数值和布尔值(例如 `syslog-tls-skip-verify` 的值)因此必须用引号(`"`)括起来。

您可以通过在 `docker container create` 或 `docker run` 中使用 `--log-driver` 标志为特定容器设置日志驱动:

```console
$ docker run \
      --log-driver syslog --log-opt syslog-address=udp://1.2.3.4:1111 \
      alpine echo hello world
```

## 选项

以下日志选项作为 `syslog` 日志驱动的选项受支持。它们可以在 `daemon.json` 中设置为默认值,通过将它们作为键值对添加到 `log-opts` JSON 数组。它们也可以通过在启动容器时为每个选项添加 `--log-opt <key>=<value>` 标志来在给定容器上设置。

| 选项                   | 描述                                                                                                                                                                                                                                                                                                                      | 示例值                                                                                            |
| :----------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------- |
| `syslog-address`         | 外部 `syslog` 服务器的地址。URI 说明符可以是 `[tcp\|udp\|tcp+tls]://host:port`、`unix://path` 或 `unixgram://path`。如果传输是 `tcp`、`udp` 或 `tcp+tls`,则默认端口为 `514`。                                                                                          | `--log-opt syslog-address=tcp+tls://192.168.1.3:514`, `--log-opt syslog-address=unix:///tmp/syslog.sock` |
| `syslog-facility`        | 要使用的 `syslog` 设施。可以是任何有效 `syslog` 设施的数字或名称。请参阅 [syslog 文档](https://tools.ietf.org/html/rfc5424#section-6.2.1)。                                                                                                                                      | `--log-opt syslog-facility=daemon`                                                                       |
| `syslog-tls-ca-cert`     | CA 签名的信任证书的绝对路径。如果地址协议不是 `tcp+tls`,则忽略。                                                                                                                                                                                                                   | `--log-opt syslog-tls-ca-cert=/etc/ca-certificates/custom/ca.pem`                                        |
| `syslog-tls-cert`        | TLS 证书文件的绝对路径。如果地址协议不是 `tcp+tls`,则忽略。                                                                                                                                                                                                                  | `--log-opt syslog-tls-cert=/etc/ca-certificates/custom/cert.pem`                                         |
| `syslog-tls-key`         | TLS 密钥文件的绝对路径。如果地址协议不是 `tcp+tls`,则忽略。                                                                                                                                                                                                                          | `--log-opt syslog-tls-key=/etc/ca-certificates/custom/key.pem`                                           |
| `syslog-tls-skip-verify` | 如果设置为 `true`,则在连接到 `syslog` 守护进程时跳过 TLS 验证。默认为 `false`。如果地址协议不是 `tcp+tls`,则忽略。                                                                                                                                                                      | `--log-opt syslog-tls-skip-verify=true`                                                                  |
| `tag`                    | 附加到 `syslog` 消息中的 `APP-NAME` 的字符串。默认情况下,Docker 使用容器 ID 的前 12 个字符来标记日志消息。请参阅[日志标签选项文档](/engine/logging/log_tags)以自定义日志标签格式。                                                                        | `--log-opt tag=mailer`                                                                                   |
| `syslog-format`          | 要使用的 `syslog` 消息格式。如果未指定,则使用本地 Unix syslog 格式,不指定主机名。指定 `rfc3164` 表示 RFC-3164 兼容格式,`rfc5424` 表示 RFC-5424 兼容格式,或 `rfc5424micro` 表示具有微秒时间戳分辨率的 RFC-5424 兼容格式。 | `--log-opt syslog-format=rfc5424micro`                                                                   |
| `labels`                 | 启动 Docker 守护进程时应用。此守护进程接受的与日志记录相关的标签的逗号分隔列表。用于高级[日志标签选项](/engine/logging/log_tags)。                                                                                                                                                 | `--log-opt labels=production_status,geo`                                                                 |
| `labels-regex`           | 启动 Docker 守护进程时应用。类似于 `labels` 且兼容。用于匹配与日志记录相关的标签的正则表达式。用于高级[日志标签选项](/engine/logging/log_tags)。                                                                                                                                                        | `--log-opt labels-regex=^(production_status\|geo)`                                                       |
| `env`                    | 启动 Docker 守护进程时应用。此守护进程接受的与日志记录相关的环境变量的逗号分隔列表。用于高级[日志标签选项](/engine/logging/log_tags)。                                                                                                                                                  | `--log-opt env=os,customer`                                                                              |
| `env-regex`              | 启动 Docker 守护进程时应用。类似于 `env` 且兼容。用于匹配与日志记录相关的环境变量的正则表达式。用于高级[日志标签选项](/engine/logging/log_tags)。                                                                                                                                                            | `--log-opt env-regex=^(os\|customer)`                                                                    |
