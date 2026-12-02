---
title: 启用 NVIDIA GPU 透传
description: 通过构建和安装用于 VFIO 透传的 NVIDIA 驱动程序包，在沙箱中运行 GPU 加速工作负载。
---

# 启用 NVIDIA GPU 透传

> [!IMPORTANT]
> GPU 透传是实验性的。`--gpu` 标志、驱动程序包和本页上的设置步骤可能会更改。

本地 Docker Sandboxes 中的 GPU 透传在物理 NVIDIA GPU 上运行工作负载。

Docker 沙箱中的 GPU 透传通过 [VFIO](https://www.kernel.org/doc/html/latest/driver-api/vfio.html) 工作，这是一个 Linux 功能，可将 PCI 设备直接分配给虚拟机。GPU 绑定到 VFIO 而不是主机的驱动程序，沙箱工作负载直接驱动硬件。

## 要求

基于 VFIO 的 GPU 透传仅支持具有 NVIDIA GPU 的 `x86_64` Linux 主机（不支持 Arm），并且需要没有其他东西使用的 GPU：无头主机带 GPU，或额外的 GPU。

主机还需要在 BIOS 中打开 IOMMU，并加载 `iommufd` 和 `vfio_pci` 内核模块：

```console
sudo modprobe -a iommufd vfio_pci
```

为了让沙箱驱动 GPU，它需要：

- 为 Docker Sandboxes 客户内核构建的 `nvidia` 和 `nvidia-uvm` 内核模块
- NVIDIA 用户空间驱动程序库和固件

Docker Sandboxes 在 `/usr/libexec/nerdbox-nvidia-bundle.erofs` 查找这些依赖项，打包为 EROFS 镜像。此包不包含在 Docker Sandboxes 中。要构建它，请参阅[构建包](#构建包)。

## 打开功能

`--gpu` 标志是隐藏的，直到您打开实验性功能和 GPU 功能标志：

```console
sbx settings set platform.allowExperimentalFeatures true
sbx settings set feature.sandbox-gpu true
```

## 构建包

每个 Docker Sandboxes 发布都会发布一个包含构建包所需所有组件的 zip 存档，名为 `nerdbox-nvidia-modules-x86_64.zip`。存档包含内核模块（`nvidia.ko` 和 `nvidia-uvm.ko`）、它们构建所针对的驱动程序版本（`VERSION`）和构建脚本。

构建脚本运行 `linux/amd64` 容器，下载匹配的 NVIDIA 驱动程序，组装包，并将其安装到 `/usr/libexec/nerdbox-nvidia-bundle.erofs`。写入该路径需要 root 权限，因此以下命令中有 `sudo`。

先决条件：

- 对 `download.nvidia.com` 的网络访问
- Docker

下载并解压存档，然后从解压目录运行脚本：

```console
curl -fSLO https://github.com/docker/sbx-releases/releases/latest/download/nerdbox-nvidia-modules-x86_64.zip
unzip nerdbox-nvidia-modules-x86_64.zip -d nvidia-modules
cd nvidia-modules
sudo ./prepare-nvidia-bundle.sh
```

如果脚本无法写入输出路径，它会将包留在当前目录中并打印完成作业的 `install` 命令。

两个环境变量覆盖脚本的默认行为：

| 变量                | 默认                                    | 目的                                                                       |
| ----------------------- | ------------------------------------------ | ----------------------------------------------------------------------------- |
| `OUTPUT`                | `/usr/libexec/nerdbox-nvidia-bundle.erofs` | 完成的包写入的位置。                                         |
| `ACCEPT_NVIDIA_LICENSE` | 无                                       | 设置为 `1` 以非交互方式接受 NVIDIA 许可证，用于脚本或 CI。 |

例如，以下命令将完成的包写入 `/mnt/some-place/nerdbox-nvidia-bundle.erofs`：

```console
OUTPUT=/mnt/some-place/nerdbox-nvidia-bundle.erofs ./prepare-nvidia-bundle.sh
```

## 安装包

如果您在运行 GPU 沙箱的 `x86_64` Linux 主机上运行脚本，并且没有覆盖 `OUTPUT`，则包已就位。如果您在其他地方构建它，请将它生成的 `nerdbox-nvidia-bundle.erofs` 文件复制到该主机的 `/usr/libexec` 目录中。

## 使用 GPU 运行沙箱

要使用 GPU 透传运行沙箱，请传递 `--gpu` 标志：

```console
sbx create --gpu claude .
```

`sbx run` 命令采用相同的标志：

```console
sbx run --gpu claude
```

该标志在创建沙箱时生效。当您重新连接到现有沙箱时传递它没有效果。

> [!IMPORTANT]
> 每个 Docker Sandboxes 发布使用特定的客户内核。您的包中的 NVIDIA 内核模块必须与该内核匹配。升级 Docker Sandboxes 后，下载新发布的 `nerdbox-nvidia-modules-x86_64.zip` 存档并再次运行脚本以重建包。

## 故障排除

### 脚本报告 `... not found in the driver download`

提取的驱动程序不包含预期的库或固件文件。确认下载完成。如果库在您的驱动程序版本中命名不同，请调整脚本中的 `DRIVER_LIB_FAMILIES`。

### Docker Sandboxes 升级后 GPU 工作负载失败

客户内核或固定的驱动程序版本可能已更改。下载新发布的存档，重新运行脚本，然后重新安装包。
