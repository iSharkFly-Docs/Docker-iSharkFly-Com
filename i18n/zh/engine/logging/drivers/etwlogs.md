---
title: ETW 日志驱动
description: 了解如何在 Docker Engine 中使用 Event Tracing for Windows (ETW) 日志驱动
---

# ETW 日志驱动

Event Tracing for Windows (ETW) 日志驱动将容器日志转发为 ETW 事件。ETW 代表 Windows 中的事件跟踪，是 Windows 中用于跟踪应用程序的通用框架。每个 ETW 事件都包含一条消息，其中包含日志及其上下文信息。然后，客户端可以创建 ETW 监听器来监听这些事件。

此日志驱动在 Windows 中注册的 ETW 提供程序具有 GUID 标识符：`{a3693192-9ed6-46d2-a981-f8226c8363bd}`。客户端创建 ETW 监听器并注册以监听来自日志驱动提供程序的事件。提供程序和监听器的创建顺序无关紧要。客户端可以创建其 ETW 监听器并开始监听来自提供程序的事件，然后再将提供程序注册到系统中。

## 使用方法

以下是如何使用 Windows 大多数安装中包含的 logman 实用程序来监听这些事件的示例：

1. `logman start -ets DockerContainerLogs -p "{a3693192-9ed6-46d2-a981-f8226c8363bd}" 0x0 -o trace.etl`
2. 通过在 Docker run 命令中添加 `--log-driver=etwlogs` 来使用 etwlogs 驱动运行容器，并生成日志消息。
3. `logman stop -ets DockerContainerLogs`
4. 这会生成一个包含事件的 etl 文件。将此文件转换为可读格式的一种方法是运行：`tracerpt -y trace.etl`。

每个 ETW 事件都包含以下格式的结构化消息字符串：

```text
container_name: %s, image_name: %s, container_id: %s, image_id: %s, source: [stdout | stderr], log: %s
```

消息中每个项目的详细信息如下：

| 字段             | 描述                                           |
| ---------------- | ---------------------------------------------- |
| `container_name` | 容器启动时的容器名称。 |
| `image_name`     | 容器镜像的名称。             |
| `container_id`   | 完整的 64 字符容器 ID。            |
| `image_id`       | 容器镜像的完整 ID。          |
| `source`         | `stdout` 或 `stderr`。                          |
| `log`            | 容器日志消息。                     |

以下是一个示例事件消息（为可读性而格式化输出）：

```yaml
container_name: backstabbing_spence,
image_name: windowsservercore,
container_id: f14bb55aa862d7596b03a33251c1be7dbbec8056bbdead1da8ec5ecebbe29731,
image_id: sha256:2f9e19bd998d3565b4f345ac9aaf6e3fc555406239a4fb1b1ba879673713824b,
source: stdout,
log: Hello world!
```

客户端可以解析此消息字符串以获取日志消息及其上下文信息。时间戳也可在 ETW 事件中获得。

> [!NOTE]
>
> 此 ETW 提供程序仅发出消息字符串，而不是特殊结构化的 ETW 事件。因此，您无需向系统注册清单文件即可读取和解释其 ETW 事件。
