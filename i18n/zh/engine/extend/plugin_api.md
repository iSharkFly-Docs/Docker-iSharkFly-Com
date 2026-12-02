---
title: Docker 插件 API
description: 如何编写 Docker 插件扩展
---

# Docker 插件 API

Docker 插件是进程外扩展，为 Docker Engine 添加功能。

本文档描述了 Docker Engine 插件 API。要查看由 Docker Engine 管理的插件信息，
请参阅 [Docker Engine 插件系统](/engine/extend/)。

本页面适用于想要开发自己的 Docker 插件的人。
如果您只想了解或使用 Docker 插件，请查看[这里](/engine/extend/legacy_plugins)。

## 什么是插件

插件是在与 Docker 守护进程相同或不同的主机上运行的进程，
它通过在守护进程主机上的插件目录之一(在[插件发现](#plugin-discovery)中描述)
中放置文件来注册自己。

插件具有人类可读的名称，这些名称是简短的小写字符串。例如，`myplugin`。

插件可以在容器内部或外部运行。目前建议在容器外部运行它们。

## 插件发现

Docker 在用户或容器尝试按名称使用插件时，通过在插件目录中查找它们来发现插件。

可以放在插件目录中的文件有三种类型。

* `.sock` 文件是 Unix 域套接字。
* `.spec` 文件是包含 URL 的文本文件，例如 `unix:///other.sock` 或 `tcp://localhost:8080`。
* `.json` 文件是包含插件完整 json 规范的文本文件。

具有 Unix 域套接字文件的插件必须与 Docker 守护进程在同一主机上运行。
如果指定远程 URL，具有 `.spec` 或 `.json` 文件的插件可以在不同的主机上运行。

Unix 域套接字文件必须位于 `/run/docker/plugins` 下，
而 spec 文件可以位于 `/etc/docker/plugins` 或 `/usr/lib/docker/plugins` 下。

文件名(不包括扩展名)确定插件名称。

例如，名为 `myplugin` 的插件可能在 `/run/docker/plugins/myplugin.sock` 创建 Unix 套接字。

如果要将定义彼此隔离，可以将每个插件定义到单独的子目录中。
例如，您可以在 `/run/docker/plugins/myplugin/myplugin.sock` 下创建 `myplugin` 套接字，
并仅在 `myplugin` 容器内挂载 `/run/docker/plugins/myplugin`。

Docker 始终首先在 `/run/docker/plugins` 中搜索 Unix 套接字。
如果套接字不存在，它会在 `/etc/docker/plugins` 和 `/usr/lib/docker/plugins` 下检查 spec 或 json 文件。
一旦找到具有给定名称的第一个插件定义，目录扫描就会停止。

### JSON 规范

这是插件的 JSON 格式:

```json
{
  "Name": "plugin-example",
  "Addr": "https://example.com/docker/plugin",
  "TLSConfig": {
    "InsecureSkipVerify": false,
    "CAFile": "/usr/shared/docker/certs/example-ca.pem",
    "CertFile": "/usr/shared/docker/certs/example-cert.pem",
    "KeyFile": "/usr/shared/docker/certs/example-key.pem"
  }
}
```

`TLSConfig` 字段是可选的，只有在存在此配置时才会验证 TLS。

## 插件生命周期

插件应该在 Docker 之前启动，在 Docker 之后停止。例如，
当为支持 `systemd` 的平台打包插件时，您可以使用
[`systemd` 依赖项](https://www.freedesktop.org/software/systemd/man/systemd.unit.html#Before=)
来管理启动和关闭顺序。

升级插件时，您应该首先停止 Docker 守护进程，升级插件，然后再次启动 Docker。

## 插件激活

当首次引用插件时——无论是用户按名称引用它
(例如 `docker run --volume-driver=foo`)还是启动已配置为使用插件的容器——
Docker 会在插件目录中查找命名插件并通过握手激活它。请参阅下面的握手 API。

插件不会在 Docker 守护进程启动时自动激活。相反，它们仅在需要时才被延迟激活或按需激活。

## Systemd 套接字激活

插件也可以由 `systemd` 套接字激活。官方的[插件助手](https://github.com/docker/go-plugins-helpers)
原生支持套接字激活。为了让插件被套接字激活，它需要一个 `service` 文件和一个 `socket` 文件。

`service` 文件(例如 `/lib/systemd/system/your-plugin.service`):

```systemd
[Unit]
Description=Your plugin
Before=docker.service
After=network.target your-plugin.socket
Requires=your-plugin.socket docker.service

[Service]
ExecStart=/usr/lib/docker/your-plugin

[Install]
WantedBy=multi-user.target
```

`socket` 文件(例如 `/lib/systemd/system/your-plugin.socket`):

```systemd
[Unit]
Description=Your plugin

[Socket]
ListenStream=/run/docker/plugins/your-plugin.sock

[Install]
WantedBy=sockets.target
```

这将允许当 Docker 守护进程连接到它们正在监听的套接字时实际启动插件
(例如守护进程第一次使用它们或其中一个插件意外停止)。

## API 设计

插件 API 是基于 HTTP 的 RPC 风格 JSON，很像 webhook。

请求从 Docker 守护进程流向插件。插件需要实现一个 HTTP 服务器
并将其绑定到"插件发现"部分中提到的 Unix 套接字。

所有请求都是 HTTP `POST` 请求。

API 通过 Accept 标头进行版本控制，当前始终设置为 `application/vnd.docker.plugins.v1+json`。

## 握手 API

通过以下"握手" API 调用激活插件。

### /Plugin.Activate

请求: 空主体

响应:

```json
{
    "Implements": ["VolumeDriver"]
}
```

响应此插件实现的 Docker 子系统列表。激活后，插件将从此子系统接收事件。

可能的值为:

* [`authz`](/engine/extend/plugins_authorization)
* [`NetworkDriver`](/engine/extend/plugins_network)
* [`VolumeDriver`](/engine/extend/plugins_volume)

## 插件重试

尝试在插件上调用方法时，会以指数退避方式重试最多 30 秒。
这在将插件打包为容器时可能会有所帮助，因为它为插件容器在任何依赖它们的用户容器失败之前
提供了启动的机会。

## 插件助手

为了简化插件开发，我们在 [docker/go-plugins-helpers](https://github.com/docker/go-plugins-helpers)
为 Docker 当前支持的每种插件提供了 `sdk`。
