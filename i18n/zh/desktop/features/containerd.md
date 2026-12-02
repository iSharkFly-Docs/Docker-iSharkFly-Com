---
title: containerd 镜像存储
description: 了解 Docker Desktop 中的 containerd 镜像存储及其如何扩展镜像管理能力。
outline:
  - 2
  - 3
---

# containerd 镜像存储

Docker Desktop 默认使用 containerd 作为其镜像存储。镜像存储是负责在文件系统上推送、拉取和存储镜像的组件。containerd 镜像存储支持多平台镜像、镜像认证和替代快照器等功能。

## 什么是 `containerd`?

`containerd` 是一个容器运行时,为容器生命周期和镜像管理提供轻量级、一致的接口。Docker Engine 在底层使用它来创建、启动和停止容器。

## 什么是 `containerd` 镜像存储?

镜像存储是负责在文件系统上推送、拉取和存储镜像的组件。

containerd 镜像存储扩展了 Docker Engine 可以原生交互的镜像类型范围。虽然这是一个低级别的架构变更,但它是解锁一系列新用例的前提条件,包括:

- [构建多平台镜像](#build-multi-platform-images)和带有认证的镜像
- 支持使用具有独特特性的 containerd 快照器,例如用于在容器启动时延迟拉取镜像的 [stargz][1],或用于点对点镜像分发的 [nydus][2] 和 [dragonfly][3]。
- 运行 [Wasm](/desktop/features/wasm) 容器的能力

[1]: https://github.com/containerd/stargz-snapshotter
[2]: https://github.com/containerd/nydus-snapshotter
[3]: https://github.com/dragonflyoss/image-service

## 经典镜像存储

经典镜像存储是 Docker 的旧版存储后端,已被 containerd 镜像存储取代。它不支持镜像索引或清单列表,因此无法在本地加载多平台镜像或构建带有认证的镜像。

大多数用户没有理由使用经典镜像存储。它适用于需要匹配旧版行为或有兼容性要求的情况。

## 切换镜像存储

containerd 镜像存储默认启用。要在镜像存储之间切换:

1. 在 Docker Desktop 中导航到 **Settings**(设置)。
2. 在 **General**(常规)选项卡中,选中或取消选中 **Use containerd for pulling and storing images**(使用 containerd 拉取和存储镜像)选项。
3. 选择 **Apply**(应用)。

> [!NOTE]
>
> Docker Desktop 为经典镜像存储和 containerd 镜像存储维护独立的镜像存储。
> 在它们之间切换时,来自非活动存储的镜像和容器会保留在磁盘上但会被隐藏,直到您切换回来。

## 构建多平台镜像

containerd 镜像存储允许您构建多平台镜像并将其加载到本地镜像存储:

&lt;script async id="asciicast-ZSUI4Mi2foChLjbevl2dxt5GD" src="https://asciinema.org/a/ZSUI4Mi2foChLjbevl2dxt5GD.js">&lt;/script>

使用经典镜像存储构建多平台镜像不受支持:

```console
$ docker build --platform=linux/amd64,linux/arm64 .
[+] Building 0.0s (0/0)
ERROR: Multi-platform build is not supported for the docker driver.
Switch to a different driver, or turn on the containerd image store, and try again.
Learn more at https://docs.docker.com/go/build-multi-platform/
```
