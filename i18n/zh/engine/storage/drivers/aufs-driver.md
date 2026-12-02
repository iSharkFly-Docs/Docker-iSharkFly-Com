---
title: AUFS 存储驱动
description: 了解如何优化 AUFS 驱动的使用。
---

# AUFS 存储驱动

> **已弃用**
>
> AUFS 存储驱动已被弃用，并在 Docker Engine v24.0 中被移除。如果您正在使用 AUFS，
> 必须在升级到 Docker Engine v24.0 之前迁移到受支持的存储驱动。
> 请阅读 [Docker 存储驱动](/engine/storage/drivers/select-storage-driver) 页面了解受支持的存储驱动。

AUFS 是一个_联合文件系统_。`aufs` 存储驱动曾经是 Ubuntu 上的 Docker 以及 Debian Stretch 之前版本用于管理镜像和层的默认存储驱动。如果您的 Linux 内核版本是 4.0 或更高，并且您使用 Docker Engine - Community，请考虑使用更新的 [overlay2](/engine/storage/drivers/overlayfs-driver)，它相比 `aufs` 存储驱动具有潜在的性能优势。

## 先决条件

- 对于 Docker Engine - Community，AUFS 在 Ubuntu 以及 Debian Stretch 之前的版本上受支持。
- 如果您使用 Ubuntu，需要将 AUFS 模块添加到内核中。如果您没有安装这些包，需要使用 `overlay2`。
- AUFS 不能使用以下后备文件系统：`aufs`、`btrfs` 或 `ecryptfs`。这意味着包含 `/var/lib/docker/aufs` 的文件系统不能是这些文件系统类型之一。

## 使用 `aufs` 存储驱动配置 Docker

如果在启动 Docker 时 AUFS 驱动已加载到内核中，并且没有配置其他存储驱动，Docker 默认会使用它。

1.  使用以下命令验证您的内核是否支持 AUFS。

    ```console
    $ grep aufs /proc/filesystems

    nodev   aufs
    ```

2.  检查 Docker 正在使用哪个存储驱动。

    ```console
    $ docker info

    <truncated output>
    Storage Driver: aufs
     Root Dir: /var/lib/docker/aufs
     Backing Filesystem: extfs
     Dirs: 0
     Dirperm1 Supported: true
    <truncated output>
    ```

3.  如果您使用的是不同的存储驱动，可能是 AUFS 未包含在内核中（在这种情况下使用了不同的默认驱动），或者 Docker 已被显式配置为使用不同的驱动。检查 `/etc/docker/daemon.json` 或 `ps auxw | grep dockerd` 的输出，查看 Docker 是否使用 `--storage-driver` 标志启动。

## `aufs` 存储驱动的工作原理

AUFS 是一个_联合文件系统_，这意味着它在单个 Linux 主机上分层多个目录，并将它们呈现为单个目录。这些目录在 AUFS 术语中称为_分支_，在 Docker 术语中称为_层_。

统一过程称为_联合挂载_。

下图显示了基于 `ubuntu:latest` 镜像的 Docker 容器。

![Ubuntu 容器的层](/assets/engine/storage/drivers/images/aufs_layers.webp)

每个镜像层和容器层在 Docker 主机上表示为 `/var/lib/docker/` 中的子目录。联合挂载提供了所有层的统一视图。目录名称与层本身的 ID 不直接对应。

AUFS 使用写时复制（CoW）策略来最大化存储效率并最小化开销。

### 示例：磁盘上的镜像和容器结构

以下 `docker pull` 命令显示 Docker 主机下载了一个包含五个层的 Docker 镜像。

```console
$ docker pull ubuntu

Using default tag: latest
latest: Pulling from library/ubuntu
b6f892c0043b: Pull complete
55010f332b04: Pull complete
2955fb827c94: Pull complete
3deef3fcbd30: Pull complete
cf9722e506aa: Pull complete
Digest: sha256:382452f82a8bbd34443b2c727650af46aced0f94a44463c62a9848133ecb1aa8
Status: Downloaded newer image for ubuntu:latest
```

#### 镜像层

> [!WARNING]: 不要直接操作 `/var/lib/docker/` 中的任何文件或目录。
> 这些文件和目录由 Docker 管理。

所有关于镜像和容器层的信息都存储在 `/var/lib/docker/aufs/` 的子目录中。

- `diff/`：每个层的**内容**，每个层存储在单独的子目录中
- `layers/`：关于镜像层如何堆叠的元数据。此目录为 Docker 主机上的每个镜像或容器层包含一个文件。每个文件包含堆栈中其下方所有层的 ID（其父层）。
- `mnt/`：挂载点，每个镜像或容器层一个，用于组装和挂载容器的统一文件系统。对于只读的镜像，这些目录始终为空。

#### 容器层

如果容器正在运行，`/var/lib/docker/aufs/` 的内容将以以下方式更改：

- `diff/`：可写容器层中引入的差异，例如新文件或修改的文件。
- `layers/`：关于可写容器层的父层的元数据。
- `mnt/`：每个运行中容器的统一文件系统的挂载点，与从容器内部看到的完全一样。

## 容器读写如何与 `aufs` 一起工作

### 读取文件

考虑三种场景，其中容器以 aufs 打开文件进行读取访问。

- **文件在容器层中不存在**：如果容器打开文件进行读取访问，而文件在容器层中尚不存在，存储驱动会在镜像层中搜索该文件，从容器层下方的层开始。从找到该文件的层读取它。

- **文件仅存在于容器层中**：如果容器打开文件进行读取访问，而文件存在于容器层中，则从那里读取。

- **文件同时存在于容器层和镜像层中**：如果容器打开文件进行读取访问，而文件存在于容器层和一个或多个镜像层中，则从容器层读取该文件。容器层中的文件会遮蔽镜像层中同名的文件。

### 修改文件或目录

考虑容器中文件被修改的一些场景。

- **首次写入文件**：容器首次写入现有文件时，该文件在容器（`upperdir`）中不存在。`aufs` 驱动执行 _copy_up_ 操作，将文件从存在该文件的镜像层复制到可写容器层。然后容器将更改写入容器层中文件的新副本。

  但是，AUFS 在文件级别而不是块级别工作。这意味着所有 copy_up 操作都会复制整个文件，即使文件非常大且只修改了其中的一小部分。这可能对容器写入性能产生明显影响。在搜索具有多层的镜像中的文件时，AUFS 可能会遭受明显的延迟。但是，copy_up 操作仅在首次写入给定文件时发生。对同一文件的后续写入将针对已复制到容器的文件副本进行操作。

- **删除文件和目录**：
  - 当在容器内删除_文件_时，会在容器层中创建一个 _whiteout_ 文件。镜像层中的文件版本不会被删除（因为镜像层是只读的）。但是，whiteout 文件会阻止它对容器可用。

  - 当在容器内删除_目录_时，会在容器层中创建一个_不透明文件_。这与 whiteout 文件的工作方式相同，可以有效地阻止访问该目录，即使它仍然存在于镜像层中。

- **重命名目录**：AUFS 不完全支持对目录调用 `rename(2)`。它返回 `EXDEV`（"不允许跨设备链接"），即使源路径和目标路径都在同一个 AUFS 层上，除非该目录没有子项。您的应用程序需要设计为处理 `EXDEV` 并回退到"复制和取消链接"策略。

## AUFS 和 Docker 性能

总结一些已经提到的性能相关方面：

- AUFS 存储驱动的性能不如 `overlay2` 驱动，但对于 PaaS 和其他类似的用例来说是一个不错的选择，其中容器密度很重要。这是因为 AUFS 有效地在多个运行的容器之间共享镜像，从而实现快速的容器启动时间和最小的磁盘空间使用。

- AUFS 在镜像层和容器之间共享文件的底层机制非常有效地使用页面缓存。

- AUFS 存储驱动可能会给容器写入性能带来显著的延迟。这是因为容器首次写入任何文件时，需要定位该文件并将其复制到容器顶部的可写层中。当这些文件存在于许多镜像层之下且文件本身很大时，这些延迟会增加并复合。

### 性能最佳实践

以下通用性能最佳实践也适用于 AUFS。

- **固态设备（SSD）**提供比旋转磁盘更快的读写速度。

- **对写入密集型工作负载使用卷**：卷为写入密集型工作负载提供最佳且最可预测的性能。这是因为它们绕过存储驱动，不会产生任何由精简配置和写时复制引入的潜在开销。卷还有其他好处，例如允许您在容器之间共享数据，即使没有正在运行的容器使用它们也能持久化。

## 相关信息

- [卷](/engine/storage/volumes)
- [了解镜像、容器和存储驱动](/engine/storage/drivers/)
- [选择存储驱动](/engine/storage/drivers/select-storage-driver)
