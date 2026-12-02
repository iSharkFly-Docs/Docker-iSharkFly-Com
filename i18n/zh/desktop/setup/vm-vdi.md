---
title: 在虚拟机或 VDI 环境中运行 Docker Desktop for Windows
description: 有关如何启用嵌套虚拟化的说明
---

# 在虚拟机或 VDI 环境中运行 Docker Desktop for Windows

Docker 建议在 Mac、Linux 或 Windows 上原生运行 Docker Desktop。但是，只要虚拟桌面配置正确，Docker Desktop for Windows 也可以在虚拟桌面内运行。

要在虚拟桌面环境中运行 Docker Desktop，根据是否支持嵌套虚拟化，你有两个选择:

- 如果你的环境支持嵌套虚拟化，你可以使用默认的本地 Linux 虚拟机运行 Docker Desktop。
- 如果不支持嵌套虚拟化，Docker 建议订阅并使用 Docker Offload。

## 使用 Docker Offload

[Docker Offload](/offload/) 允许你将容器工作负载转移到高性能的完全托管云环境，实现无缝混合体验。

Docker Offload 在不支持嵌套虚拟化的虚拟桌面环境中非常有用。在这些环境中，Docker Desktop 可以使用 Docker Offload 确保你仍然可以构建和运行容器，而无需依赖本地虚拟化。

Docker Offload 将 Docker Desktop 客户端与 Docker 引擎解耦，允许 Docker CLI 和 Docker Desktop 仪表板与基于云的资源交互，就像它们在本地一样。当你运行容器时，Docker 会配置一个安全、隔离且临时的云环境，通过 SSH 隧道连接到 Docker Desktop。尽管在远程运行，诸如绑定挂载和端口转发等功能仍然可以无缝工作，提供类似本地的体验。

有关更多信息，请参阅 [Docker Offload 产品页面](https://www.docker.com/products/docker-offload/)和 [Docker Offload 文档](/offload/)。

## 使用嵌套虚拟化时的虚拟桌面支持

> [!NOTE]
>
> 仅 Docker Business 客户可以在虚拟桌面上运行 Docker Desktop。

Docker 支持包括在虚拟机中安装和运行 Docker Desktop，前提是正确启用了嵌套虚拟化。

| 平台 | 支持状态 |
| :--- | :--- |
| VMware ESXi | 支持。已由 Docker 测试。 |
| Azure VM | 支持。已由 Docker 测试。 |
| Nutanix 驱动的 VDI | 支持，前提是底层 Windows 环境支持 WSL 2 或 Windows 容器模式。 |
| 任何其他虚拟机管理程序 | 不支持。 |

有关 Docker Desktop 支持的更多信息，请参阅[获取支持](/support/)。

### 持久性和非持久性环境

无论使用哪个平台，Docker Desktop 支持都依赖于虚拟桌面在会话之间的持久性:

- 持久性 VDI 环境: 支持。你在会话之间获得相同的虚拟桌面实例，保留已安装的软件和配置。
- 非持久性 VDI 环境: 不支持。Docker Desktop 不支持操作系统在会话之间重置的环境，每次都需要重新安装或重新配置。

对于故障排除问题和 Docker 无法控制的间歇性故障，你应该联系虚拟机管理程序供应商。每个虚拟机管理程序供应商提供不同级别的支持。例如，Microsoft 支持在本地和 Azure 上运行嵌套 Hyper-V，但有一些版本限制。VMware ESXi 可能并非如此。

Docker 不支持在虚拟机或 VDI 环境中在同一台机器上运行多个 Docker Desktop 实例。

> [!TIP]
>
> 如果你在 Citrix VDI 中运行 Docker Desktop，请注意 Citrix 可以与各种底层虚拟机管理程序一起使用，例如 VMware、Hyper-V、Citrix Hypervisor/XenServer。Docker Desktop 需要嵌套虚拟化，而 Citrix Hypervisor/XenServer 不支持嵌套虚拟化。
>
> 请与你的 Citrix 管理员或 VDI 基础设施团队确认正在使用哪个虚拟机管理程序，以及是否启用了嵌套虚拟化。

## 启用嵌套虚拟化

在不使用 Docker Offload 的虚拟机上安装 Docker Desktop 之前，你必须启用嵌套虚拟化。

### 在 VMware ESXi 上启用嵌套虚拟化

在 vSphere VM 中嵌套其他虚拟机管理程序（如 Hyper-V）[不是受支持的场景](https://kb.vmware.com/s/article/2009916)。但是，在 VMware ESXi VM 中运行 Hyper-V VM 在技术上是可行的，并且根据版本，ESXi 包含硬件辅助虚拟化作为受支持的功能。内部测试使用了具有 1 个 CPU、4 个核心和 12GB 内存的 VM。

有关如何向客户操作系统公开硬件辅助虚拟化的步骤，[请参阅 VMware 的文档](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/8-0/vsphere-virtual-machine-administration/configuring-virtual-machine-hardwarevsphere-vm-admin/configure-virtual-machine-cpu-resourcesvsphere-vm-admin.html#GUID-58028e27-5353-4bc0-9808-4ff3ca399e49-en_GUID-2A98801C-68E8-47AF-99ED-00C63E4857F6__GUID-CF3C6412-1260-4EE2-9997-4019A1D136FD)。

### 在 Azure 虚拟机上启用嵌套虚拟化

Microsoft 支持在 Azure VM 中运行 Hyper-V 的嵌套虚拟化。

对于 Azure 虚拟机，[请检查所选的 VM 大小是否支持嵌套虚拟化](https://docs.microsoft.com/en-us/azure/virtual-machines/sizes)。Microsoft 提供了[有关 Azure VM 大小的有用列表](https://docs.microsoft.com/en-us/azure/virtual-machines/acu)，并突出显示了当前支持嵌套虚拟化的大小。内部测试使用了 D4s_v5 机器。使用此规格或更高规格以获得 Docker Desktop 的最佳性能。

## Nutanix 驱动的 VDI 上的 Docker Desktop 支持

如果使用 Windows 容器模式，请确认 Nutanix 环境支持 Hyper-V 或替代的 Windows 容器后端。

与任何虚拟桌面一样，仅支持持久性环境。请参阅[持久性和非持久性环境](#persistent-and-non-persistent-environments)。

对于 WSL 2 相关问题，请联系 Nutanix 支持。对于 Docker Desktop 特定问题，请联系 Docker 支持。
