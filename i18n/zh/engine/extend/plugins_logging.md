---
title: Docker 日志驱动插件
description: 日志驱动插件。
---

# Docker 日志驱动插件

本文档描述了 Docker 的日志驱动插件。

日志驱动使用户能够将容器日志转发到另一个服务进行处理。
Docker 包含多个内置的日志驱动，但无法通过内置驱动支持所有用例。
插件允许 Docker 支持广泛的日志服务，而无需在主 Docker 代码库中嵌入这些服务的客户端库。
有关更多信息，请参阅[插件文档](/engine/extend/legacy_plugins)。

## 创建日志插件

日志插件的主要接口使用与其他插件类型相同的 JSON+HTTP RPC 协议。
请参阅[示例](https://github.com/cpuguy83/docker-log-driver-test)插件
以获取日志插件的参考实现。该示例包装了内置的 `jsonfilelog` 日志驱动。

## LogDriver 协议

日志插件必须在插件激活期间注册为 `LogDriver`。激活后，用户可以将插件指定为日志驱动。

日志插件必须实现两个 HTTP 端点:

### `/LogDriver.StartLogging`

向插件发出信号，表示容器正在启动，插件应该开始接收日志。

日志将通过请求中定义的文件进行流式传输。在 Linux 上，此文件是 FIFO。
日志插件目前不支持 Windows。

请求:

```json
{
  "File": "/path/to/file/stream",
  "Info": {
          "ContainerID": "123456"
  }
}
```

`File` 是需要使用的日志流的路径。每次调用 `StartLogging` 都应该提供不同的文件路径，
即使是插件之前已经接收过日志的容器也是如此。该文件由 Docker 使用随机生成的名称创建。

`Info` 是有关正在记录的容器的详细信息。这相当自由格式，但由以下结构定义:

```go
type Info struct {
	Config              map[string]string
	ContainerID         string
	ContainerName       string
	ContainerEntrypoint string
	ContainerArgs       []string
	ContainerImageID    string
	ContainerImageName  string
	ContainerCreated    time.Time
	ContainerEnv        []string
	ContainerLabels     map[string]string
	LogPath             string
	DaemonName          string
}
```

`ContainerID` 将始终与此结构一起提供，但其他字段可能为空或缺失。

响应:

```json
{
  "Err": ""
}
```

如果在此请求期间发生错误，请在响应的 `Err` 字段中添加错误消息。
如果没有错误，则可以发送空响应(`{}`)或 `Err` 字段的空值。

此时驱动应该正在从传入的文件消费日志消息。
如果消息未被消费，可能会导致容器在尝试写入其 stdio 流时阻塞。

日志流消息编码为协议缓冲区。protobuf 定义在
[moby 仓库](https://github.com/moby/moby/blob/master/api/types/plugins/logdriver/entry.proto)中。

由于协议缓冲区不是自定界的，您必须使用以下流格式从流中解码它们:

```text
[size][message]
```

其中 `size` 是 4 字节大端序二进制编码的 uint32。在这种情况下，`size` 定义了下一条消息的大小。
`message` 是实际的日志条目。

流编码器/解码器的参考 golang 实现可以在
[这里](https://github.com/docker/docker/blob/master/api/types/plugins/logdriver/io.go)找到

### `/LogDriver.StopLogging`

向插件发出信号以停止从定义的文件收集日志。
收到响应后，Docker 将删除该文件。您必须确保在响应此请求之前
收集流上的所有日志，否则存在丢失日志数据的风险。

此端点上的请求并不意味着容器已被删除，只是它已停止。

请求:

```json
{
  "File": "/path/to/file/stream"
}
```

响应:

```json
{
  "Err": ""
}
```

如果在此请求期间发生错误，请在响应的 `Err` 字段中添加错误消息。
如果没有错误，则可以发送空响应(`{}`)或 `Err` 字段的空值。

## 可选端点

日志插件可以实现两个额外的日志端点:

### `/LogDriver.Capabilities`

定义日志驱动的功能。您必须实现此端点，Docker 才能利用任何已定义的功能。

请求:

```json
{}
```

响应:

```json
{
  "ReadLogs": true
}
```

支持的功能:

- `ReadLogs` - 这告诉 Docker 插件能够将日志读回客户端。
报告支持 `ReadLogs` 的插件必须实现 `/LogDriver.ReadLogs` 端点

### `/LogDriver.ReadLogs`

将日志读回客户端。当调用 `docker logs <container>` 时使用。

为了让 Docker 使用此端点，插件必须在调用 `/LogDriver.Capabilities` 时指定。

请求:

```json
{
  "ReadConfig": {},
  "Info": {
    "ContainerID": "123456"
  }
}
```

`ReadConfig` 是用于读取的选项列表，它由以下 golang 结构定义:

```go
type ReadConfig struct {
	Since  time.Time
	Tail   int
	Follow bool
}
```

- `Since` 定义应该发送的最早日志。
- `Tail` 定义要读取的行数(例如，像命令 `tail -n 10`)
- `Follow` 表示客户端希望在读取现有日志后保持连接以接收新的日志消息。

`Info` 与 `/LogDriver.StartLogging` 中定义的类型相同。它应该用于确定要读取哪组日志。

响应:

```text
{{ log stream }}
```

响应应该是使用与插件从 Docker 消费的消息相同格式的编码日志消息。
