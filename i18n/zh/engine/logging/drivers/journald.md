---
title: Journald 日志驱动
description: 了解如何在 Docker Engine 中使用 Journald 日志驱动
---

# Journald 日志驱动

`journald` 日志驱动将容器日志发送到 [`systemd` 日志](https://www.freedesktop.org/software/systemd/man/systemd-journald.service.html)。可以使用 `journalctl` 命令、通过 `journal` API 或使用 `docker logs` 命令来检索日志条目。

除了日志消息本身的文本外,`journald` 日志驱动还会在每条消息中存储以下元数据到日志中:

| 字段                                | 描述                                                                                                                                           |
| :----------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `CONTAINER_ID`                       | 容器 ID,截断为 12 个字符。                                                                                                          |
| `CONTAINER_ID_FULL`                  | 完整的 64 字符容器 ID。                                                                                                                   |
| `CONTAINER_NAME`                     | 容器启动时的名称。如果使用 `docker rename` 重命名容器,新名称不会反映在日志条目中。 |
| `CONTAINER_TAG`, `SYSLOG_IDENTIFIER` | 容器标签([日志标签选项文档](/engine/logging/log_tags))。                                                                                      |
| `CONTAINER_PARTIAL_MESSAGE`          | 标记日志完整性的字段。改进长日志行的日志记录。                                                                                  |
| `IMAGE_NAME`                         | 容器镜像的名称。                                                                                                                      |

## 使用方法

要将 `journald` 驱动用作默认日志驱动,请在 `daemon.json` 文件中将 `log-driver` 和 `log-opts` 键设置为适当的值。有关使用 `daemon.json` 配置 Docker 的更多信息,请参阅 [daemon.json](/reference/cli/dockerd#daemon-configuration-file)。

> [!NOTE]
>
> 如果您使用的是 Docker Desktop,请通过 Docker Desktop 仪表板编辑守护进程配置。打开 **设置** 并选择 **Docker Engine**。
> 有关详细信息,请参阅 [Docker Engine 设置](/desktop/settings-and-maintenance/settings#docker-engine)。

以下示例将日志驱动设置为 `journald`:

```json
{
  "log-driver": "journald"
}
```

重启 Docker 以使更改生效。

要为特定容器配置日志驱动,请在 `docker run` 命令中使用 `--log-driver` 标志。

```console
$ docker run --log-driver=journald ...
```

## 选项

使用 `--log-opt NAME=VALUE` 标志来指定额外的 `journald` 日志驱动选项。

| 选项         | 必需 | 描述                                                                                                                                                                   |
| :------------- | :------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `tag`          | 可选 | 指定模板以在 journald 日志中设置 `CONTAINER_TAG` 和 `SYSLOG_IDENTIFIER` 值。请参阅[日志标签选项文档](/engine/logging/log_tags)以自定义日志标签格式。 |
| `labels`       | 可选 | 以逗号分隔的标签键列表,如果为容器指定了这些标签,则应包含在消息中。                                                 |
| `labels-regex` | 可选 | 类似于 labels 且兼容。用于匹配与日志记录相关的标签的正则表达式。用于高级[日志标签选项](/engine/logging/log_tags)。                                |
| `env`          | 可选 | 以逗号分隔的环境变量键列表,如果为容器指定了这些变量,则应包含在消息中。                               |
| `env-regex`    | 可选 | 类似于 `env` 且兼容。用于匹配与日志记录相关的环境变量的正则表达式。用于高级[日志标签选项](/engine/logging/log_tags)。                    |

如果 `label` 和 `env` 选项之间发生冲突,则 `env` 的值优先。每个选项都会向日志消息的属性添加额外的字段。

以下是记录到 journald 所需的日志选项示例。

```console
$ docker run \
    --log-driver=journald \
    --log-opt labels=location \
    --log-opt env=TEST \
    --env "TEST=false" \
    --label location=west \
    your/application
```

此配置还指示驱动在有效负载中包含标签 location 和环境变量 `TEST`。如果省略 `--env "TEST=false"` 或 `--label location=west` 参数,则不会在 journald 日志中设置相应的键。

## 关于容器名称的注意事项

在 `CONTAINER_NAME` 字段中记录的值是容器在启动时设置的名称。如果使用 `docker rename` 重命名容器,新名称不会反映在日志条目中。日志条目将继续使用原始名称。

## 使用 `journalctl` 检索日志消息

使用 `journalctl` 命令检索日志消息。您可以应用过滤表达式来限制检索到的消息仅与特定容器相关:

```console
$ sudo journalctl CONTAINER_NAME=webserver
```

您可以使用其他过滤器进一步限制检索的消息。`-b` 标志仅检索自上次系统启动以来生成的消息:

```console
$ sudo journalctl -b CONTAINER_NAME=webserver
```

`-o` 标志指定检索的日志消息的格式。使用 `-o json` 以 JSON 格式返回日志消息。

```console
$ sudo journalctl -o json CONTAINER_NAME=webserver
```

### 查看启用了 TTY 的容器的日志

如果在容器上启用了 TTY,在检索日志消息时可能会在输出中看到 `[10B blob data]`。
原因是 `\r` 附加在行尾,而 `journalctl` 不会自动删除它,除非设置了 `--all`:

```console
$ sudo journalctl -b CONTAINER_NAME=webserver --all
```

## 使用 `journal` API 检索日志消息

此示例使用 `systemd` Python 模块检索容器日志:

```python
import systemd.journal

reader = systemd.journal.Reader()
reader.add_match('CONTAINER_NAME=web')

for msg in reader:
    print('{CONTAINER_ID_FULL}: {MESSAGE}'.format(**msg))
```
