---
title: 选择存储驱动
description: 了解如何为您的容器选择合适的存储驱动。
---

# 选择存储驱动

理想情况下，写入容器可写层的数据应该很少，您应该使用 Docker 卷来写入数据。然而，某些工作负载需要能够写入容器的可写层。这就是存储驱动发挥作用的地方。

> [!NOTE]
> Docker Engine 29.0 及更高版本默认使用
> [containerd 镜像存储](/engine/storage/containerd) 进行全新安装。
> 如果您从早期版本升级，您的守护进程将继续使用本页描述的经典存储驱动。
> 您可以按照 [containerd 镜像存储](/engine/storage/containerd) 文档中的说明迁移到 containerd 镜像存储。

Docker 支持多种存储驱动，使用可插拔的架构。存储驱动控制如何在 Docker 主机上存储和管理镜像和容器。在您阅读了 [存储驱动概述](/engine/storage/drivers/) 之后，下一步是为您的工作负载选择最佳的存储驱动。在最常见的场景中，使用具有最佳整体性能和稳定性的存储驱动。

> [!NOTE]
> 本页讨论 Linux 上 Docker Engine 的存储驱动。如果您在 Windows 作为主机操作系统上运行 Docker 守护进程，
> 唯一支持的存储驱动是 windowsfilter。有关更多信息，请参阅
> [windowsfilter](/engine/storage/drivers/windowsfilter-driver)。

Docker Engine 在 Linux 上提供以下存储后端：

| 后端                        | 描述                                                                                                                                                                                                                                                       |
| :-------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `containerd` (snapshotters) | Docker Engine 29.0 及更高版本的默认选项。使用 containerd 快照器进行镜像存储。支持多平台镜像和证明。详见 [containerd 镜像存储](/engine/storage/containerd)。                                                 |
| `overlay2`                  | 经典存储驱动。在所有当前支持的 Linux 发行版中兼容性最广泛，并且不需要额外配置。                                                                                                                    |
| `fuse-overlayfs`            | 仅适用于在不支持无根 `overlay2` 的主机上运行无根 Docker。自 Linux 内核 5.11 起不再需要，因为 `overlay2` 在无根模式下可以工作。详见 [无根模式文档](/engine/security/rootless/)。 |
| `btrfs` 和 `zfs`            | 允许高级选项，如创建快照，但需要更多的维护和设置。每种都依赖于正确配置的后备文件系统。                                                                                          |
| `vfs`                       | 用于测试目的，以及无法使用写时复制文件系统的情况。性能较差，通常不建议用于生产环境。                                                                                    |

<!-- markdownlint-disable reference-links-images -->

如果未明确配置存储驱动，Docker Engine 有一个优先级列表来选择使用哪个存储驱动，前提是存储驱动满足先决条件，并自动选择兼容的存储驱动。您可以在 [Docker Engine 29.10.1 的源代码](https://github.com/moby/moby/blob/docker-v29.10.1/daemon/graphdriver/driver_linux.go)中查看顺序。
{ #storage-driver-order }

<!-- markdownlint-enable reference-links-images -->

某些存储驱动要求您对后备文件系统使用特定格式。如果您有使用特定后备文件系统的外部要求，这可能会限制您的选择。请参阅 [支持的后备文件系统](#supported-backing-filesystems)。

在您缩小可选择的存储驱动范围后，您的选择取决于工作负载的特性和所需的稳定性水平。请参阅 [其他注意事项](#other-considerations) 以帮助做出最终决定。

## 每个 Linux 发行版支持的存储驱动

> [!NOTE]
> 在 Docker Desktop 上不支持通过编辑守护进程配置文件来修改存储驱动。Docker Desktop 默认使用
> [containerd 镜像存储](/desktop/features/containerd)（4.34 及更高版本的全新安装）。
> 以下表格也不适用于无根模式下的 Docker Engine。有关无根模式下可用的驱动，请参阅
> [无根模式文档](/engine/security/rootless/)。

本节仅适用于经典存储驱动。如果您使用 containerd 镜像存储（Docker Engine 29.0+ 的默认选项），请改为参阅 [containerd 镜像存储文档](/engine/storage/containerd)。

您的操作系统和内核可能不支持每个经典存储驱动。例如，`btrfs` 仅在您的系统使用 `btrfs` 作为存储时才受支持。通常，以下配置在最新版本的 Linux 发行版上可以工作：

| Linux 发行版     | 默认经典驱动        | 替代驱动             |
| :--------------- | :------------------ | :------------------- |
| Ubuntu           | `overlay2`          | `zfs`, `vfs`         |
| Debian           | `overlay2`          | `vfs`                |
| CentOS           | `overlay2`          | `zfs`, `vfs`         |
| Fedora           | `overlay2`          | `zfs`, `vfs`         |
| SLES 15          | `overlay2`          | `vfs`                |
| RHEL             | `overlay2`          | `vfs`                |

对于使用经典存储驱动的系统，`overlay2` 在各个 Linux 发行版中提供了广泛的兼容性。对于写入密集型工作负载，使用 Docker 卷，而不是依赖于向容器可写层写入数据。

`vfs` 存储驱动通常不是最佳选择，主要用于在不支持其他存储驱动的情况下进行调试。在使用 `vfs` 存储驱动之前，请务必阅读有关[其性能和存储特性及限制](/engine/storage/drivers/vfs-driver)的内容。

上表中的建议已知适用于大量用户。如果您使用推荐的配置并发现可重现的问题，很可能会很快得到修复。如果您要使用的驱动根据此表不推荐，您可以自行承担风险运行它。您仍然可以并且应该报告遇到的任何问题。但是，此类问题的优先级低于使用推荐配置时遇到的问题。

根据您的 Linux 发行版，可能还有其他存储驱动可用，如 `btrfs`。这些存储驱动可能对特定用例有优势，但可能需要额外的设置或维护，这使得它们不适合常见场景。有关详细信息，请参阅这些存储驱动的文档。

## 支持的后备文件系统

就 Docker 而言，后备文件系统是 `/var/lib/docker/` 所在的文件系统。某些存储驱动仅适用于特定的后备文件系统。

| 存储驱动         | 支持的后备文件系统                                    |
| :--------------- | :---------------------------------------------------- |
| `overlay2`       | `xfs` with ftype=1, `ext4`, `btrfs`（以及更多）       |
| `fuse-overlayfs` | 任何文件系统                                          |
| `btrfs`          | `btrfs`                                               |
| `zfs`            | `zfs`                                                 |
| `vfs`            | 任何文件系统                                          |

> [!NOTE]
>
> 如果文件系统具有所需的功能，大多数文件系统应该都可以工作。
> 有关更多信息，请参阅 [OverlayFS](https://www.kernel.org/doc/html/latest/filesystems/overlayfs.html)。


## 其他注意事项

### 工作负载的适用性

除其他因素外，每个存储驱动都有自己的性能特征，使其或多或少适合不同的工作负载。考虑以下一般性原则：

- `overlay2` 在文件级别而不是块级别操作。这更有效地使用内存，但在写入密集型工作负载中，容器的可写层可能会变得相当大。
- 块级存储驱动（如 `btrfs` 和 `zfs`）在写入密集型工作负载中表现更好（尽管不如 Docker 卷）。
- `btrfs` 和 `zfs` 需要大量内存。
- `zfs` 是高密度工作负载（如 PaaS）的不错选择。

每个存储驱动的文档中提供了有关性能、适用性和最佳实践的更多信息。

### 共享存储系统和存储驱动

如果您使用 SAN、NAS、硬件 RAID 或其他共享存储系统，这些系统可能提供高可用性、提高的性能、精简配置、去重和压缩。在许多情况下，Docker 可以在这些存储系统之上工作，但 Docker 并不与它们紧密集成。

每个 Docker 存储驱动都基于 Linux 文件系统或卷管理器。请务必遵循在共享存储系统之上操作存储驱动（文件系统或卷管理器）的现有最佳实践。例如，如果在共享存储系统之上使用 ZFS 存储驱动，请务必遵循在该特定共享存储系统之上操作 ZFS 文件系统的最佳实践。

### 稳定性

对于某些用户来说，稳定性比性能更重要。尽管 Docker 认为这里提到的所有存储驱动都是稳定的，但有些是较新的，仍在积极开发中。一般来说，`overlay2` 提供最高的稳定性。

### 使用您自己的工作负载进行测试

您可以在不同的存储驱动上运行自己的工作负载来测试 Docker 的性能。确保使用等效的硬件和工作负载来匹配生产条件，这样您就可以看到哪个存储驱动提供最佳的整体性能。

## 检查当前的存储驱动

每个单独存储驱动的详细文档详细介绍了使用给定存储驱动的所有设置步骤。

要查看 Docker 当前使用的存储驱动，请使用 `docker info` 并查找 `Storage Driver` 行：

```console
$ docker info

Containers: 0
Images: 0
Storage Driver: overlay2
 Backing Filesystem: xfs
<...>
```

要更改存储驱动，请参阅新存储驱动的具体说明。某些驱动需要额外的配置，包括对 Docker 主机上的物理或逻辑磁盘的配置。

> [!IMPORTANT]
>
> 当您更改存储驱动时，任何现有的镜像和容器都将变得不可访问。这是因为新的存储驱动无法使用它们的层。
> 如果您恢复更改，您可以再次访问旧的镜像和容器，但使用新驱动拉取或创建的任何镜像和容器将变得不可访问。

## 相关信息

- [存储驱动](/engine/storage/drivers/)
- [`overlay2` 存储驱动](/engine/storage/drivers/overlayfs-driver)
- [`btrfs` 存储驱动](/engine/storage/drivers/btrfs-driver)
- [`zfs` 存储驱动](/engine/storage/drivers/zfs-driver)
- [`windowsfilter` 存储驱动](/engine/storage/drivers/windowsfilter-driver)
