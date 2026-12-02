---
title: 访问授权插件
description: 如何创建授权插件来管理对 Docker 守护进程的访问控制。
---

# 访问授权插件

本文档描述了 Docker Engine 中可用的 Docker Engine 插件。
要查看由 Docker Engine 管理的插件信息，请参阅 [Docker Engine 插件系统](/engine/extend/)。

Docker 开箱即用的授权模型是全有或全无。任何有权限访问 Docker 守护进程的用户
都可以运行任何 Docker 客户端命令。对于使用 Docker 的 Engine API 联系守护进程的调用者也是如此。
如果您需要更强的访问控制，可以创建授权插件并将它们添加到 Docker 守护进程配置中。
使用授权插件，Docker 管理员可以配置细粒度的访问策略来管理对 Docker 守护进程的访问。

任何具有适当技能的人都可以开发授权插件。这些技能，最基本的，是 Docker 知识、
对 REST 的理解和扎实的编程知识。本文档描述了授权插件开发人员可用的架构、状态和方法信息。

## 基本原则

Docker 的[插件基础设施](/engine/extend/plugin_api)通过使用通用 API 加载、删除和
与第三方组件通信来实现扩展 Docker。访问授权子系统是使用此机制构建的。

使用此子系统，您无需重新构建 Docker 守护进程来添加授权插件。
您可以将插件添加到已安装的 Docker 守护进程。您确实需要重新启动 Docker 守护进程来添加新插件。

授权插件根据当前身份验证上下文和命令上下文批准或拒绝对 Docker 守护进程的请求。
身份验证上下文包含所有用户详细信息和身份验证方法。命令上下文包含所有相关的请求数据。

授权插件必须遵循 [Docker 插件 API](/engine/extend/plugin_api) 中描述的规则。
每个插件必须位于[插件发现](/engine/extend/plugin_api#plugin-discovery)部分下描述的目录中。

> [!NOTE]
> 缩写 `AuthZ` 和 `AuthN` 分别表示授权和身份验证。

## 默认用户授权机制

如果在 [Docker 守护进程](https://docs.docker.com/engine/security/https/)中启用了 TLS，
默认的用户授权流程从证书主题名称中提取用户详细信息。
也就是说，`User` 字段设置为客户端证书主题通用名称，`AuthenticationMethod` 字段设置为 `TLS`。

## 基本架构

您负责将插件注册为 Docker 守护进程启动的一部分。您可以安装多个插件并将它们链接在一起。
此链可以排序。对守护进程的每个请求都按顺序通过链传递。只有当所有插件都授予对资源的访问权限时，
才会授予访问权限。

当通过 CLI 或 Engine API 向 Docker 守护进程发出 HTTP 请求时，
身份验证子系统将请求传递给已安装的身份验证插件。请求包含用户(调用者)和命令上下文。
插件负责决定是允许还是拒绝请求。

下面的序列图描述了允许和拒绝授权流程:

![授权允许流程](/assets/engine/extend/images/authz_allow.png)

![授权拒绝流程](/assets/engine/extend/images/authz_deny.png)

发送到插件的每个请求都包括经过身份验证的用户、HTTP 标头和请求/响应主体。
仅将用户名和使用的身份验证方法传递给插件。最重要的是，不传递用户凭据或令牌。

> [!NOTE]
> 授权插件仅对 Docker 守护进程的 HTTP API 的请求强制执行。gRPC 方法调用，
> 无论是本地分派还是通过 `POST /grpc` 升级，都不受授权的约束。
> 此外，`Content-Type` 为 `application/json` 的 HTTP 请求/响应主体会被转发；
> 任何其他类型的主体对插件不可见，也不能用于强制执行，即使守护进程对此数据采取行动。

对于可能劫持 HTTP 连接(`HTTP Upgrade`)的命令，例如 `exec`，
授权插件仅针对初始 HTTP 请求调用。一旦插件批准该命令，授权就不适用于流程的其余部分。
具体来说，流数据不会传递给授权插件。对于返回分块 HTTP 响应的命令，
例如 `logs` 和 `events`，仅将 HTTP 请求发送到授权插件。

Engine 的授权中间件故障关闭: 当插件返回错误或返回 `Allow: false` 时，
请求被拒绝，错误被呈现给客户端。插件也应该故障关闭: 如果插件无法自信地评估请求，
它应该返回错误或 `Allow: false`。

> [!WARNING]
> 由于插件从守护进程接收[**原始**请求主体](#authzpluginauthzreq)，
> 它必须应用与守护进程相同的解码语义，以确保它评估守护进程将对其执行操作的请求。
> 守护进程使用 Go 的 [`encoding/json.Unmarshal`](https://pkg.go.dev/encoding/json#Unmarshal) 解码 JSON。
>
> 同样的要求适用于响应主体。依赖 `ResponseBody` 检查进行编辑或内容过滤的插件
> 应将其策略限制为其响应作为单次写入生成的端点(REST 风格 API 响应的典型情况)。
> 对于响应是流式传输或可能通过多次写入超过[缓冲区](#response-body-size-and-partial-buffering)的命令，
> 不要依赖 `ResponseBody` 做出与安全相关的决策；在守护进程前的单独层中执行过滤。

### 响应主体大小和部分缓冲

在守护进程的 HTTP 处理程序和插件的响应授权回调(`responseModifier`，
在 [`pkg/authorization/response.go`](https://github.com/moby/moby/blob/master/pkg/authorization/response.go) 中定义)
之间保存响应主体的内部缓冲区具有 64 KiB (`maxBufferSize`) 的固定容量。

对于大多数非流式端点，无论总大小如何，都会缓冲完整响应以供插件检查，
因为 Go 的 `encoding/json` 编码器将完整的有效负载序列化为单个底层写入。
上面提到的流式响应排除(例如 `logs` 和 `events`)是此 64 KiB 阈值与流式处理程序
使用的 `io.WriteFlusher` 写入模式相结合的实际效果，其中每次写入都会立即排空到客户端，
因此在处理程序返回时不再可用于插件检查。

在请求/响应处理期间，某些授权流程可能需要对 Docker 守护进程进行额外查询。
要完成此类流程，插件可以像普通用户一样调用守护进程 API。
要启用这些额外查询，插件必须为管理员提供配置适当身份验证和安全策略的方法。

## Docker 客户端流程

要启用和配置授权插件，插件开发人员必须支持本节中详述的 Docker 客户端交互。

### 设置 Docker 守护进程

使用 `--authorization-plugin=PLUGIN_ID` 格式的专用命令行标志启用授权插件。
该标志提供一个 `PLUGIN_ID` 值。此值可以是插件的套接字或规范文件的路径。
授权插件可以在不重启守护进程的情况下加载。有关更多信息，
请参阅 [`dockerd` 文档](/reference/cli/dockerd#configuration-reload-behavior)。

```console
$ dockerd --authorization-plugin=plugin1 --authorization-plugin=plugin2,...
```

Docker 的授权子系统支持多个 `--authorization-plugin` 参数。

### 调用授权命令(允许)

```console
$ docker pull centos
<...>
f1b10cd84249: Pull complete
<...>
```

### 调用未授权命令(拒绝)

```console
$ docker pull centos
<...>
docker: Error response from daemon: authorization denied by plugin PLUGIN_NAME: volumes are not allowed.
```

### 插件错误

```console
$ docker pull centos
<...>
docker: Error response from daemon: plugin PLUGIN_NAME failed with error: AuthZPlugin.AuthZReq: Cannot connect to the Docker daemon. Is the docker daemon running on this host?.
```

## API 架构和实现

除了 Docker 的标准插件注册方法外，每个插件都应该实现以下两种方法:

* `/AuthZPlugin.AuthZReq` 此授权请求方法在 Docker 守护进程处理客户端请求之前调用。

* `/AuthZPlugin.AuthZRes` 此授权响应方法在响应从 Docker 守护进程返回到客户端之前调用。

#### /AuthZPlugin.AuthZReq

请求

```json
{
    "User":              "The user identification",
    "UserAuthNMethod":   "The authentication method used",
    "RequestMethod":     "The HTTP method",
    "RequestURI":        "The HTTP request URI",
    "RequestBody":       "Byte array containing the raw HTTP request body",
    "RequestHeader":     "Byte array containing the raw HTTP request header as a map[string][]string "
}
```

响应

```json
{
    "Allow": "Determined whether the user is allowed or not",
    "Msg":   "The authorization message",
    "Err":   "The error message if things go wrong"
}
```

#### /AuthZPlugin.AuthZRes

请求:

```json
{
    "User":              "The user identification",
    "UserAuthNMethod":   "The authentication method used",
    "RequestMethod":     "The HTTP method",
    "RequestURI":        "The HTTP request URI",
    "RequestBody":       "Byte array containing the raw HTTP request body",
    "RequestHeader":     "Byte array containing the raw HTTP request header as a map[string][]string",
    "ResponseBody":      "Byte array containing the raw HTTP response body",
    "ResponseHeader":    "Byte array containing the raw HTTP response header as a map[string][]string",
    "ResponseStatusCode":"Response status code"
}
```

响应:

```json
{
   "Allow":              "Determined whether the user is allowed or not",
   "Msg":                "The authorization message",
   "Err":                "The error message if things go wrong"
}
```

### 请求授权

每个插件必须支持两种请求授权消息格式，一种从守护进程到插件，然后从插件到守护进程。
下表详细说明了每条消息中预期的内容。

#### 守护进程 -> 插件

名称                   | 类型              | 描述
-----------------------|-------------------|-------------------------------------------------------
User                   | string            | 用户标识
Authentication method  | string            | 使用的身份验证方法
Request method         | enum              | HTTP 方法 (GET/DELETE/POST)
Request URI            | string            | 包括 API 版本的 HTTP 请求 URI，由客户端发送 (例如，v.1.17/containers/json)
Request headers        | map[string]string | 请求标头作为键值对(不包括授权标头)
Request body           | []byte            | 原始请求主体

#### 插件 -> 守护进程

名称    | 类型   | 描述
--------|--------|----------------------------------------------------------------------------------
Allow   | bool   | 布尔值，指示是否允许或拒绝请求
Msg     | string | 授权消息(如果访问被拒绝，将返回给客户端)
Err     | string | 错误消息(如果插件遇到错误，将返回给客户端。提供的字符串值可能出现在日志中，因此不应包含机密信息)

### 响应授权

插件必须支持两种授权消息格式，一种从守护进程到插件，然后从插件到守护进程。
下表详细说明了每条消息中预期的内容。

#### 守护进程 -> 插件

名称                    | 类型              | 描述
----------------------- |------------------ |----------------------------------------------------
User                    | string            | 用户标识
Authentication method   | string            | 使用的身份验证方法
Request method          | string            | HTTP 方法 (GET/DELETE/POST)
Request URI             | string            | 包括 API 版本的 HTTP 请求 URI，由客户端发送 (例如，v.1.17/containers/json)
Request headers         | map[string]string | 请求标头作为键值对(不包括授权标头)
Request body            | []byte            | 原始请求主体
Response status code    | int               | 来自 Docker 守护进程的状态码
Response headers        | map[string]string | 响应标头作为键值对
Response body           | []byte            | 原始 Docker 守护进程响应主体

#### 插件 -> 守护进程

名称    | 类型   | 描述
--------|--------|----------------------------------------------------------------------------------
Allow   | bool   | 布尔值，指示是否允许或拒绝响应
Msg     | string | 授权消息(如果访问被拒绝，将返回给客户端)
Err     | string | 错误消息(如果插件遇到错误，将返回给客户端。提供的字符串值可能出现在日志中，因此不应包含机密信息)
