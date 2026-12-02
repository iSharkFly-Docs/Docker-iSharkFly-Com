---
title: JSON File 日志驱动
description: 了解如何在 Docker Engine 中使用 json-file 日志驱动
---

# JSON File 日志驱动

默认情况下,Docker 会捕获所有容器的标准输出(和标准错误),并使用 JSON 格式将它们写入文件。JSON 格式会为每一行标注其来源(`stdout` 或 `stderr`)及其时间戳。每个日志文件仅包含有关一个容器的信息。

```json
{
  "log": "Log line is here\n",
  "stream": "stdout",
  "time": "2019-01-01T11:11:11.111111111Z"
}
```

> [!WARNING]
>
> `json-file` 日志驱动使用基于文件的存储。这些文件专门由 Docker 守护进程访问。使用外部工具与这些文件交互可能会干扰 Docker 的日志系统并导致意外行为,应避免这样做。

## 使用方法

要将 `json-file` 驱动用作默认日志驱动,请在 `daemon.json` 文件中将 `log-driver` 和 `log-opts` 键设置为适当的值。有关使用 `daemon.json` 配置 Docker 的更多信息,请参阅 [daemon.json](/reference/cli/dockerd#daemon-configuration-file)。

> [!NOTE]
>
> 如果您使用的是 Docker Desktop,请通过 Docker Desktop 仪表板编辑守护进程配置。打开 **设置** 并选择 **Docker Engine**。
> 有关详细信息,请参阅 [Docker Engine 设置](/desktop/settings-and-maintenance/settings#docker-engine)。

以下示例将日志驱动设置为 `json-file`,并设置 `max-size` 和 `max-file` 选项以启用自动日志轮转。

```json
{
  "log-driver": "json-file",
  "log-opts": {
    "max-size": "10m",
    "max-file": "3"
  }
}
```

> [!NOTE]
>
> `daemon.json` 配置文件中的 `log-opts` 配置选项必须作为字符串提供。布尔值和数值(例如上面示例中的 `max-file` 值)因此必须用引号(`"`)括起来。

重启 Docker 以使更改对新创建的容器生效。现有容器不会自动使用新的日志配置。

您可以通过在 `docker container create` 或 `docker run` 中使用 `--log-driver` 标志为特定容器设置日志驱动:

```console
$ docker run \
      --log-driver json-file --log-opt max-size=10m \
      alpine echo hello world
```

### 选项

`json-file` 日志驱动支持以下日志选项:

| 选项         | 描述                                                                                                                                                                                                   | 示例值                                      |
| :------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :------------------------------------------------- |
| `max-size`     | 日志轮转前的最大大小。正整数加单位修饰符(`k`、`m` 或 `g`;不区分大小写)。默认为 -1(无限制)。                                          | `--log-opt max-size=10m`                           |
| `max-file`     | 可以存在的最大日志文件数。如果轮转日志创建了多余的文件,则删除最旧的文件。**仅在同时设置 `max-size` 时有效。** 正整数。默认为 1。 | `--log-opt max-file=3`                             |
| `labels`       | 启动 Docker 守护进程时应用。此守护进程接受的与日志记录相关的标签的逗号分隔列表。用于高级[日志标签选项](/engine/logging/log_tags)。                                              | `--log-opt labels=production_status,geo`           |
| `labels-regex` | 类似于 `labels` 且兼容。用于匹配与日志记录相关的标签的正则表达式。用于高级[日志标签选项](/engine/logging/log_tags)。                                                              | `--log-opt labels-regex=^(production_status\|geo)` |
| `env`          | 启动 Docker 守护进程时应用。此守护进程接受的与日志记录相关的环境变量的逗号分隔列表。用于高级[日志标签选项](/engine/logging/log_tags)。                               | `--log-opt env=os,customer`                        |
| `env-regex`    | 类似于 `env` 且兼容。用于匹配与日志记录相关的环境变量的正则表达式。用于高级[日志标签选项](/engine/logging/log_tags)。                                                  | `--log-opt env-regex=^(os\|customer)`              |
| `compress`     | 切换轮转日志的压缩。默认为 `false`(无压缩)。                                                                                                                                   | `--log-opt compress=true`                          |

### 示例

此示例启动一个 `alpine` 容器,该容器最多可以拥有 3 个日志文件,每个文件不超过 10 兆字节。

```console
$ docker run -it --log-opt max-size=10m --log-opt max-file=3 alpine ash
```
