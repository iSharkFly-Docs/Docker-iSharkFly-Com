---
title: Docker Engine 的 containerd 镜像存储
description: 了解 containerd 镜像存储
---

# Docker Engine 的 containerd 镜像存储

containerd 镜像存储是 Docker Engine 29.0 及更高版本全新安装时的默认存储后端。如果您从早期版本升级，守护进程将继续使用传统的图形驱动程序（overlay2），直到您启用 containerd 镜像存储。

containerd 是行业标准的容器运行时，使用快照器而不是经典存储驱动程序来存储镜像和容器数据。

> [!NOTE]
> 在使用用户命名空间重新映射（`userns-remap`）时，containerd 镜像存储不可用。有关详细信息，请参见
> [moby#47377](https://github.com/moby/moby/issues/47377)。

## 为什么使用 containerd 镜像存储

containerd 镜像存储使用快照器来管理镜像层在文件系统上的存储和访问方式。这与经典的图形驱动程序（如 overlay2）不同。

containerd 镜像存储实现：

- 在本地构建和存储多平台镜像。使用经典存储驱动程序，您需要外部构建器来构建多平台镜像。
- 处理包含证明（来源、SBOM）的镜像。这些使用经典存储不支持的镜像索引。
- 运行 Wasm 容器。containerd 镜像存储支持 WebAssembly 工作负载。
- 使用高级快照器。containerd 支持可插拔快照器，这些快照器提供诸如镜像延迟拉取（stargz）或点对点镜像分发（nydus、dragonfly）等功能。

对于大多数用户来说，切换到 containerd 镜像存储是透明的。存储后端会更改，但您的工作流程保持不变。

## 磁盘空间使用

对于相同的镜像，containerd 镜像存储比传统存储驱动程序使用更多的磁盘空间。这是因为 containerd 以压缩和未压缩格式存储镜像，而传统驱动程序仅存储未压缩的层。

当您拉取镜像时，containerd 保留压缩层（从注册表接收的）并将它们提取到磁盘。这种双重存储意味着每个层占用更多空间。压缩格式可以更快地拉取和推送，但需要额外的磁盘容量。

> [!IMPORTANT]
> containerd 使用与 Docker 数据目录分离的存储路径。
> 如果您以前为 Docker 配置了自定义数据目录（例如，使用不同的分区），containerd 的存储不会自动移动到该位置。您需要单独配置 containerd 的数据目录，以避免填满根分区。
>
> 要配置 containerd 的数据目录，请参见
> [配置数据目录位置](/engine/daemon/#configure-the-data-directory-location)。

如果磁盘空间受限，请考虑以下内容：

- 使用 `docker image prune` 定期清理未使用的镜像
- 使用 `docker system df` 监控磁盘使用情况
- [配置数据目录](/engine/daemon/#configure-the-data-directory-location)
  以使用具有足够空间的分区

## 在 Docker Engine 上启用 containerd 镜像存储

如果您从早期的 Docker Engine 版本升级，则需要手动启用 containerd 镜像存储。

> [!IMPORTANT]
> 切换存储后端会临时隐藏使用另一个后端创建的镜像和容器。您的数据仍在磁盘上。要再次访问旧镜像，请切换回以前的存储配置。

在 `/etc/docker/daemon.json` 文件中添加以下配置：

```json
{
  "features": {
    "containerd-snapshotter": true
  }
}
```

保存文件并重启守护进程：

```console
$ sudo systemctl restart docker
```

重启守护进程后，验证您正在使用 containerd 镜像存储：

```console
$ docker info -f '{{ .DriverStatus }}'
[[driver-type io.containerd.snapshotter.v1]]
```

默认情况下，Docker Engine 使用 `overlayfs` containerd 快照器。

> [!NOTE]
> 当您启用 containerd 镜像存储时，overlay2 驱动程序的现有镜像和容器会保留在磁盘上，但变为隐藏状态。如果您切换回 overlay2，它们会重新出现。要将现有镜像与 containerd 镜像存储一起使用，请先将它们推送到注册表，或使用 `docker save` 导出它们。

## 延迟拉取

使用延迟拉取，容器可以在镜像完全下载之前启动。
远程快照器根据容器的需要从注册表获取层数据。

当配置为使用 `nydus`、`overlaybd`、`soci` 或 `stargz` 快照器时，Docker Engine 默认启用延迟拉取。
对于其他快照器，包括默认的 `overlayfs`，Docker 在容器启动之前下载所有层内容，除非您明确启用延迟拉取。

在延迟拉取期间，如果快照器可以远程挂载层或已经拥有其快照，Docker 会跳过下载该层。
Docker 下载所有其他层。
例如，stargz 快照器可以远程挂载 eStargz 层，但必须下载纯 gzip 层，除非它们的快照已经存在。

### 保存和推送镜像

延迟拉取的镜像即使 containerd 内容存储中缺少某些层内容也可以运行。
但是，缺少的内容会影响保存和推送：

- `docker save` 可能会失败或产生不完整的归档而不报告错误。
- `docker push` 无法上传缺少的层，但如果目标注册表支持从源仓库挂载它们，则可以重用它们。

运行镜像并不能保证填充 containerd 内容存储中缺少的内容。
例如，stargz 快照器将其获取的数据保留在自己的缓存中。
有关详细信息，请参见 [moby#53878](https://github.com/moby/moby/issues/53878)。

### 配置

要禁用延迟拉取，请在 `/etc/docker/daemon.json` 中将 `lazy-pull` 功能设置为 `false`：

```json
{
  "features": {
    "containerd-snapshotter": true,
    "lazy-pull": false
  }
}
```

重新加载守护进程配置以将设置应用于后续拉取。
对于您已经延迟拉取的镜像，请再次拉取它们以下载缺少的内容。

要为默认列表之外的快照器启用延迟拉取，请将 `lazy-pull` 设置为 `true`。

## 实验性自动迁移

Docker Engine 包含一个实验性功能，可以在某些条件下自动切换到 containerd 镜像存储。**此功能是实验性的**。它适用于想要测试它的人，但建议的方法是[从头开始](#enable-containerd-image-store-on-docker-engine)。

> [!CAUTION]
> 自动迁移功能是实验性的，可能无法在所有场景中可靠地工作。在尝试使用它之前，请创建备份。

要启用自动迁移，请在 `/etc/docker/daemon.json` 中添加 `containerd-migration` 功能：

```json
{
  "features": {
    "containerd-migration": true
  }
}
```

您还可以设置 `DOCKER_MIGRATE_SNAPSHOTTER_THRESHOLD` 环境变量，以便在没有容器且所有镜像层的总大小等于或低于阈值时，守护进程自动切换。该值是人类可读的大小（例如，`200M` 或 `1G`）。对于 systemd：

```console
$ sudo systemctl edit docker.service
```

添加：

```ini
[Service]
Environment="DOCKER_MIGRATE_SNAPSHOTTER_THRESHOLD=200M"
```

如果您没有运行或停止的容器，并且所有镜像层的总大小为 200M 或更少，守护进程会在重启时切换到 containerd 镜像存储。您的 overlay2 数据会保留在磁盘上，但变为隐藏状态。

## 其他资源

要了解有关 containerd 镜像存储及其在 Docker Desktop 中的功能的更多信息，请参见
[Docker Desktop 上的 containerd 镜像存储](/desktop/features/containerd)。
