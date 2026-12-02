---
title: 在 Docker 守护进程中运行 containerd
description: 配置 Docker Engine 在 Docker 守护进程进程中运行实验性的 containerd 服务器
---

# 在 Docker 守护进程中运行 containerd

从 Docker Engine 29.7.0 开始，Docker 守护进程可以在与 `dockerd` 相同的进程中运行 containerd。
默认情况下，守护进程将 containerd 作为单独的进程启动和管理。

> [!CAUTION]
>
> 嵌入式 containerd 是一个实验性功能。其行为可能会改变，或者该功能可能会在未来版本中被移除。

嵌入模式改变了守护进程启动和与 containerd 通信的方式。
嵌入式服务器仍然在 containerd 套接字上监听，但守护进程和 BuildKit 通过内存连接来访问它。
任务 shim 继续作为单独的进程运行并通过套接字连接。

当 Docker 使用 containerd 镜像存储时，性能优势最大。
任何镜像交互都会使用 containerd 的内容 API，用于元数据请求以及构成镜像清单、配置和层的字节。
单独的 containerd 进程会将这些读写分割成跨越 Unix 套接字或命名管道的 gRPC 消息。
嵌入模式通过内存连接发送相同的消息，避免了操作系统套接字调用和此数据密集路径的内核传输。

嵌入式服务器不包括容器运行时接口 (CRI)。
你不能同时启用 `embedded-containerd` 和 `cri-containerd`。

## 启用嵌入式 containerd

在[守护进程配置文件](/engine/daemon/#configuration-file)中添加 `embedded-containerd` 功能：

```json
{
  "features": {
    "embedded-containerd": true
  }
}
```

重启 Docker 守护进程：

```console
$ sudo systemctl restart docker
```

`embedded-containerd` 功能优先于使用 `--containerd` 守护进程标志设置的 containerd 地址。
这种行为意味着设置了 containerd 地址的打包服务配置不会阻止嵌入式 containerd 启动。

> [!IMPORTANT]
>
> 嵌入式 containerd 将其状态保存在 Docker 数据根目录下，默认为 `/var/lib/docker/containerd/daemon`。
> 主机上安装的 containerd 将其自己的状态保存在其他位置，例如 `/var/lib/containerd`。
> 如果守护进程之前使用了这样的 containerd，存储在那里的容器和镜像在嵌入模式下将不可用。

你也可以在手动启动 `dockerd` 时启用该功能：

```console
$ sudo dockerd --feature embedded-containerd
```

## 验证配置

运行 `docker info` 并检查实验模式警告：

```console
$ docker info
...
NOTE: Running with experimental embedded-containerd mode. In a future release,
this mode may be used by default when no system containerd is available, rather
than starting and supervising a separate containerd process. The option used to
enable this mode may also change.
```

## 直接连接到嵌入式 containerd

嵌入式服务器为 containerd 客户端（如 `ctr` 和 `nerdctl`）提供了一个端点。
在 Linux 上，端点是 `<exec-root>/containerd/containerd.sock`。
使用默认守护进程配置时，此路径为：

```text
/var/run/docker/containerd/containerd.sock
```

在 Windows 上，服务器默认使用命名管道。请查看 Docker 守护进程启动日志以获取端点地址。

默认情况下，Docker Engine 将容器存储在 `moby` containerd 命名空间中。
例如，在 Linux 上使用 `ctr` 列出它们：

```console
$ sudo ctr --address /var/run/docker/containerd/containerd.sock \
  --namespace moby containers list
```

> [!WARNING]
>
> 该端点对调试很有用，但守护进程拥有其后面的状态。
> 不要将其视为通用的 containerd 端点：其地址和命名空间的布局可能会改变，
> 其他客户端所做的更改可能会与守护进程冲突。
