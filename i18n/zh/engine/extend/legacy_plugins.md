---
title: 使用 Docker Engine 插件
description: 如何通过插件扩展为 Docker 添加额外功能
---

# 使用 Docker Engine 插件

本文档描述了 Docker Engine 中通常可用的 Docker Engine 插件。
要查看由 Docker 管理的插件信息，请参阅 [Docker Engine 插件系统](/engine/extend/)。

> [!NOTE]
> 旧版插件已被 Docker Engine 的托管插件系统取代。
> 对于由 Docker 安装和管理的插件，请使用
> [`docker plugin install`](/reference/cli/docker/plugin/install)
> 和 [Docker Engine 插件系统](/engine/extend/)。本页列出的第三方插件
> 仅供历史参考，已归档的项目将相应标记。

您可以通过加载第三方插件来扩展 Docker Engine 的功能。
本页解释了插件的类型，并提供了几个 Docker 卷和网络插件的链接。

## 插件类型

插件扩展 Docker 的功能。它们有特定的类型。例如，
[卷插件](/engine/extend/plugins_volume) 可能使 Docker 卷能够跨多个 Docker 主机持久化，
而[网络插件](/engine/extend/plugins_network) 可能提供网络管道。

目前 Docker 支持授权、卷和网络驱动插件。将来它将支持其他插件类型。

## 安装插件

请遵循插件文档中的说明。

## 查找插件

以下部分概述了使用旧版插件模型的第三方插件。

### 网络插件

| 插件                                                                             | 描述                                                                                                                                                                                                                                                                                                                                            |
| :--------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [Contiv Networking](https://github.com/contiv/netplugin)                           | 一个开源网络插件，为多租户微服务部署提供基础设施和安全策略，同时为非容器工作负载提供与物理网络的集成。Contiv Networking 实现了 Docker 1.9 及更高版本中可用的远程驱动程序和 IPAM API。                                               |
| [Kuryr Network Plugin](https://github.com/openstack/kuryr)                         | 一个网络插件，作为 OpenStack Kuryr 项目的一部分开发，通过利用 OpenStack 网络服务 Neutron 实现 Docker 网络 (libnetwork) 远程驱动程序 API。它还包括一个 IPAM 驱动程序。                                                                                                                   |
| [Kathará Network Plugin](https://github.com/KatharaFramework/NetworkPlugin)        | Kathará 使用的 Docker 网络插件，这是一个开源的基于容器的网络仿真系统，用于显示交互式演示/课程、在沙箱环境中测试生产网络或开发新的网络协议。                                                                                                                       |

### 卷插件

| 插件                                                                                             | 描述                                                                                                                                                                                                                                                                                                   |
|:---------------------------------------------------------------------------------------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [Azure File Storage plugin](https://github.com/Azure/azurefile-dockervolumedriver) (已归档)      | 允许您使用 SMB 3.0 协议将 Microsoft [Azure File Storage](https://azure.microsoft.com/blog/azure-file-storage-now-generally-available/) 共享作为卷挂载到 Docker 容器。[了解更多](https://azure.microsoft.com/blog/persistent-docker-volumes-with-azure-file-storage/)。             |
| [BeeGFS Volume Plugin](https://github.com/RedCoolBeans/docker-volume-beegfs)                       | 一个开源卷插件，用于在 BeeGFS 并行文件系统中创建持久卷。                                                                                                                                                                                                                   |
| [Blockbridge plugin](https://github.com/blockbridge/blockbridge-docker-volume)                     | 一个卷插件，提供对一组可扩展的基于容器的持久存储选项的访问。它支持单主机和多主机 Docker 环境，具有包括租户隔离、自动配置、加密、安全删除、快照和 QoS 等功能。                           |
| [Contiv Volume Plugin](https://github.com/contiv/volplugin)                                        | 一个开源卷插件，提供基于意图的多租户、持久、分布式存储。它支持 Ceph 和 NFS。                                                                                                                                                      |
| [Convoy plugin](https://github.com/rancher/convoy) (已归档)                                      | 一个支持各种存储后端的卷插件，包括设备映射器和 NFS。它是一个用 Go 编写的简单独立可执行文件，并提供了支持供应商特定扩展的框架，例如快照、备份和恢复。                                                                |
| [DigitalOcean Block Storage plugin](https://github.com/omallo/docker-volume-plugin-dostorage)      | 通过自动将给定的块存储卷附加到 DigitalOcean droplet 并使卷的内容可供在该 droplet 上运行的 Docker 容器使用，将 DigitalOcean 的[块存储解决方案](https://www.digitalocean.com/products/storage/)集成到 Docker 生态系统中。  |
| [DRBD plugin](https://www.drbd.org/en/supported-projects/docker)                                   | 一个卷插件，提供由 [DRBD](https://www.drbd.org) 复制的高可用存储。写入 docker 卷的数据在 DRBD 节点集群中复制。                                                                                                                                |
| [Flocker plugin](https://github.com/ScatterHQ/flocker) (已归档)                                  | 一个卷插件，为 Docker 提供多主机可移植卷，使您能够运行数据库和其他有状态容器，并在机器集群中移动它们。                                                                                                                          |
| [Fuxi Volume Plugin](https://github.com/openstack-archive/fuxi) (已归档)                         | 一个卷插件，作为 OpenStack Kuryr 项目的一部分开发，通过利用 OpenStack 块存储服务 Cinder 实现 Docker 卷插件 API。                                                                                                                                |
| [gce-docker plugin](https://github.com/mcuadros/gce-docker) (已归档)                             | 一个能够附加、格式化和挂载 Google Compute [持久磁盘](https://cloud.google.com/compute/docs/disks/persistent-disks)的卷插件。                                                                                                                                                             |
| [GlusterFS plugin](https://github.com/calavera/docker-volume-glusterfs) (已归档)                 | 一个卷插件，使用 GlusterFS 为 Docker 提供多主机卷管理。                                                                                                                                                                                                                       |
| [Horcrux Volume Plugin](https://github.com/muthu-r/horcrux)                                        | 一个卷插件，允许按需、版本控制地访问您的数据。Horcrux 是一个用 Go 编写的开源插件，支持 SCP、[Minio](https://www.minio.io) 和 Amazon S3。                                                                                                                |
| [HPE 3Par Volume Plugin](https://github.com/hpe-storage/python-hpedockerplugin/)                   | 一个支持 HPE 3Par 和 StoreVirtual iSCSI 存储阵列的卷插件。                                                                                                                                                                                                                                 |
| [IPFS Volume Plugin](https://github.com/vdemeester/docker-volume-ipfs) (已归档)                  | 一个开源卷插件，允许使用 [ipfs](https://ipfs.io/) 文件系统作为卷。                                                                                                                                                                                                            |
| [Keywhiz plugin](https://github.com/calavera/docker-volume-keywhiz) (已归档)                     | 一个使用 Keywhiz 作为中央存储库提供凭据和秘密管理的插件。                                                                                                                                                                                                                               |
| [Linode Volume Plugin](https://github.com/linode/docker-volume-linode)                             | 一个插件，增加了从 Linode 内部将 Linode 块存储作为 Docker 卷管理的能力。 |
| [Local Persist Plugin](https://github.com/CWSpear/local-persist)                                   | 一个卷插件，通过允许您在主机上的任何位置指定挂载点来扩展默认 `local` 驱动程序的功能，这使文件能够*始终持久化*，即使通过 `docker volume rm` 删除卷也是如此。                                                                         |
| [NetApp Plugin](https://github.com/NetApp/netappdvp) (nDVP)                                        | 一个卷插件，为 NetApp 存储组合与 Docker 生态系统提供直接集成。nDVP 包支持从存储平台到 Docker 主机的存储资源配置和管理，并提供了一个强大的框架，用于在未来添加其他平台。 |
| [Netshare plugin](https://github.com/ContainX/docker-volume-netshare)                              | 一个为 NFS 3/4、AWS EFS 和 CIFS 文件系统提供卷管理的卷插件。                                                                                                                                                                                                                   |
| [Nimble Storage Volume Plugin](https://scod.hpedev.io/docker_volume_plugins/hpe_nimble_storage/index.html) | 一个与 Nimble Storage Unified Flash Fabric 阵列集成的卷插件。该插件将阵列卷功能抽象给 Docker 管理员，以允许自助配置安全的多租户卷和克隆。                                                                           |
| [OpenStorage Plugin](https://github.com/libopenstorage/openstorage)                                | 一个集群感知的卷插件，为文件和块存储解决方案提供卷管理。它实现了一个供应商中立的规范，用于实现 CoS、加密和快照等扩展。它有基于 FUSE、NFS、NBD 和 EBS 等的示例驱动程序。                   |
| [Portworx Volume Plugin](https://github.com/portworx/px-dev)                                       | 一个卷插件，将任何服务器转变为横向扩展的融合计算/存储节点，使用无共享存储后端提供容器粒度存储和跨任何节点的高可用卷，该后端可与任何 docker 调度程序配合使用。                                                        |
| [Quobyte Volume Plugin](https://github.com/quobyte/docker-volume)                                  | 一个将 Docker 连接到 [Quobyte](https://www.quobyte.com/containers) 数据中心文件系统(一个通用的可扩展和容错存储平台)的卷插件。                                                                                                                               |
| [REX-Ray plugin](https://github.com/emccode/rexray)                                                | 一个用 Go 编写的卷插件，为包括 VirtualBox、EC2、Google Compute Engine、OpenStack 和 EMC 在内的许多平台提供高级存储功能。                                                                                                                                   |
| [Virtuozzo Storage and Ploop plugin](https://github.com/virtuozzo/docker-volume-ploop)             | 一个支持 Virtuozzo Storage 分布式云文件系统以及 ploop 设备的卷插件。                                                                                                                                                                                                    |
| [VMware vSphere Storage Plugin](https://github.com/vmware/docker-volume-vsphere)                   | 适用于 vSphere 的 Docker 卷驱动程序使客户能够满足 vSphere 环境中 Docker 容器的持久存储需求。                                                                                                                                                                  |

### 授权插件

| 插件                                                               | 描述                                                                                                                                                                                                                                                                                                                          |
|:---------------------------------------------------------------------|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [Casbin AuthZ Plugin](https://github.com/casbin/casbin-authz-plugin) | 基于 [Casbin](https://github.com/casbin/casbin) 的授权插件，支持 ACL、RBAC、ABAC 等访问控制模型。访问控制模型可以自定义。策略可以持久化到文件或数据库。                                                                                                     |
| [HBM plugin](https://github.com/kassisol/hbm)                        | 一个授权插件，防止使用某些参数执行命令。                                                                                                                                                              |
| [Twistlock AuthZ Broker](https://github.com/twistlock/authz)         | 一个基本的可扩展授权插件，直接在主机上或容器内运行。此插件允许您定义用户策略，它在授权期间进行评估。如果使用 --tlsverify 标志启动 Docker 守护进程(从证书通用名称中提取用户名)，则提供基本授权。 |

## 插件故障排除

如果您在加载插件后遇到 Docker 问题，请向插件作者寻求帮助。
Docker 团队可能无法为您提供协助。

## 编写插件

如果您对为 Docker 编写插件或了解它们的内部工作原理感兴趣，
请参阅 [Docker 插件参考](/engine/extend/plugin_api)。
