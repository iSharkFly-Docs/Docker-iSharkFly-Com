---
title: 探索 Kubernetes 视图
description: 了解如何在 Docker Desktop 上部署到 Kubernetes
---

# 探索 Kubernetes 视图

Docker Desktop 包含独立的 Kubernetes 服务器和客户端，以及 Docker CLI 集成，使您能够直接在本机上进行本地 Kubernetes 开发和测试。

Kubernetes 服务器在 Docker 容器内作为单节点或多节点集群运行。这种轻量级设置可帮助您探索 Kubernetes 功能、测试工作负载，并与其他 Docker 功能并行使用容器编排。

## 启用 Kubernetes

1. 打开 Docker Desktop Dashboard 并选择 **Kubernetes** 视图。
2. 选择**创建集群**。
3. 选择您的集群类型：
   - **Kubeadm** 创建单节点集群，版本由 Docker Desktop 设置。
   - **kind** 创建多节点集群，您可以设置版本和节点数量。
   有关每种集群类型的更多详细信息，请参阅[集群配置方法](#cluster-provisioning-method)。
4. 可选：选择**显示系统容器（高级）**以在使用 Docker 命令时查看内部容器。
5. 选择**创建**。

这将设置将 Kubernetes 服务器作为容器运行所需的镜像，并在系统的 `/usr/local/bin/kubectl`（Mac）或 `C:\Program Files\Docker\Docker\resources\bin\kubectl.exe`（所有用户安装）或 `%LOCALAPPDATA%\Programs\DockerDesktop\resources\bin\kubectl.exe`（单用户安装）（Windows）位置安装 `kubectl` 命令行工具。如果您使用 Homebrew 或其他方法安装了 `kubectl` 并遇到冲突，请删除 `/usr/local/bin/kubectl`。

   > [!NOTE]
   >
   > Docker Desktop for Linux 默认不包含 `kubectl`。您可以按照 [Kubernetes 安装指南](https://kubernetes.io/docs/tasks/tools/install-kubectl-linux/)单独安装它。确保 `kubectl` 二进制文件安装在 `/usr/local/bin/kubectl`。

以下操作也会在 Docker Desktop 后端和 VM 中触发：

- 生成证书和集群配置
- 下载并安装 Kubernetes 内部组件
- 集群启动
- 安装用于网络和存储的附加控制器

启用 Kubernetes 后，其状态会显示在 Docker Desktop Dashboard 页脚和 Docker 菜单中。

您可以使用以下命令检查您使用的 Kubernetes 版本：

```console
$ kubectl version
```

### 集群配置方法

Docker Desktop Kubernetes 可以使用 `kubeadm` 或 `kind` 配置器进行配置。

`kubeadm` 是较旧的配置器。它支持单节点集群，您无法选择 kubernetes 版本，配置速度比 `kind` 慢，并且不受[增强容器隔离](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/)（ECI）支持，这意味着如果启用了 ECI，集群可以工作但不受 ECI 保护。

`kind` 是较新的配置器。它支持多节点集群（以实现更真实的 Kubernetes 设置），您可以选择 Kubernetes 版本，配置速度比 `kubeadm` 快，并且受 ECI 支持 - 启用 ECI 后，Kubernetes 集群在非特权 Docker 容器中运行，从而使其更加安全。

| 功能               | `kubeadm` | `kind` |
| :----------------- | :-------: | :----: |
| 多节点集群支持     |    否     |   是   |
| Kubernetes 版本选择器 |  否    |   是   |
| 配置速度           |  ~1 分钟  | ~30 秒 |
| 受 ECI 支持        |    否     |   是   |
| 适用于 containerd 镜像存储 | 是 | 是   |
| 适用于 Docker 镜像存储 | 是    | 否     |

## 仪表板视图

启用 Kubernetes 集群后，**Kubernetes** 视图会显示实时仪表板视图，显示：

- 顶部的命名空间选择器
- 所选命名空间中的资源实时列表 - Pod、服务、部署
- 创建、删除或修改资源时自动更新

## 验证安装

确认您的集群正在运行：

```console
$ kubectl get nodes
NAME                 STATUS    ROLES            AGE       VERSION
docker-desktop       Ready     control-plane    3h        v1.29.1
```

如果 kubectl 指向另一个环境，请切换到 Docker Desktop 上下文：

```console
$ kubectl config use-context docker-desktop
```

>[!TIP]
>
> 如果没有上下文显示，请尝试：
>
> - 在命令提示符或 PowerShell 中运行命令。
> - 将 `KUBECONFIG` 环境变量设置为指向您的 `.kube/config` 文件。


有关 `kubectl` 的更多信息，请参阅 [`kubectl` 文档](https://kubernetes.io/docs/reference/kubectl/overview/)。

## 编辑或停止您的集群

启用 Kubernetes 后：

- 选择**编辑集群**以修改配置。例如，在 **kubeadm** 和 **kind** 之间切换，或更改节点数量。
- 选择**停止**以禁用集群。将显示进度，**Kubernetes** 视图返回到**创建集群**屏幕。这将停止并删除 Kubernetes 容器，并删除 `/usr/local/bin/kubectl` 命令。

## 升级您的集群

Kubernetes 集群不会随 Docker Desktop 更新自动升级。要升级集群，您必须在 **Kubernetes** 设置中手动选择**重置集群**。

## 为 Kubernetes 控制平面镜像配置自定义镜像仓库

Docker Desktop 使用容器运行 Kubernetes 控制平面。默认情况下，Docker Desktop 从 Docker Hub 拉取关联的容器镜像。拉取的镜像取决于[集群配置模式](#cluster-provisioning-method)。

例如，在 `kind` 模式下，需要以下镜像：

```console
docker.io/kindest/node:<tag>
docker.io/envoyproxy/envoy:<tag>
docker.io/docker/desktop-cloud-provider-kind:<tag>
docker.io/docker/desktop-containerd-registry-mirror:<tag>
```

在 `kubeadm` 模式下，需要以下镜像：

```console
docker.io/docker/desktop-kubernetes:<tag>
docker.io/docker/desktop-storage-provisioner:<tag>
docker.io/docker/desktop-vpnkit-controller:<tag>
docker.io/docker/desktop-kubernetes-etcd:<tag>
docker.io/docker/desktop-kubernetes-coredns:<tag>
docker.io/docker/desktop-kubernetes-pause:<tag>
docker.io/docker/desktop-kubernetes-apiserver:<tag>
docker.io/docker/desktop-kubernetes-controller-manager:<tag>
docker.io/docker/desktop-kubernetes-scheduler:<tag>
docker.io/docker/desktop-kubernetes-proxy:<tag>
```

镜像标签由 Docker Desktop 根据多个因素自动选择，包括使用的 Kubernetes 版本。每个镜像的标签各不相同，并且可能在 Docker Desktop 版本之间发生变化。要保持了解，请监控 Docker Desktop 发行说明。

> [!NOTE]
>
> 您可以运行 `docker desktop kubernetes images list` 列出当前安装的 Docker Desktop 版本使用的 Kubernetes 镜像。
> 有关更多信息，请参阅 [Docker Desktop CLI](/reference/cli/docker/desktop/kubernetes/images)。

为了适应不允许访问 Docker Hub 的场景，管理员可以配置 Docker Desktop 使用 [KubernetesImagesRepository](/desktop/enterprise/hardened-desktop/settings-management/configure-json-file#kubernetes) 设置从不同的仓库（例如镜像）拉取上述列出的镜像，如下所示。

镜像名称可以分解为 `[registry[:port]/][namespace/]repository[:tag]` 组件。
`KubernetesImagesRepository` 设置允许用户覆盖镜像名称的 `[registry[:port]/][namespace]` 部分。

例如，如果 Docker Desktop Kubernetes 配置为 `kind` 模式，并且 `KubernetesImagesRepository` 设置为 `my-registry:5000/kind-images`，则 Docker Desktop 将从以下位置拉取镜像：

```console
my-registry:5000/kind-images/node:<tag>
my-registry:5000/kind-images/envoy:<tag>
my-registry:5000/kind-images/desktop-cloud-provider-kind:<tag>
my-registry:5000/kind-images/desktop-containerd-registry-mirror:<tag>
```

这些镜像应该从 Docker Hub 中的相应镜像克隆/镜像。标签也必须与 Docker Desktop 预期的匹配。

设置此功能的推荐方法如下：

1. 使用所需的集群配置方法启动 Kubernetes：`kubeadm` 或 `kind`。
2. Kubernetes 启动后，使用以下任一方法：
   - `docker desktop kubernetes images list` 列出当前 Docker Desktop 安装将拉取的镜像标签
   - `docker ps` 查看 Docker Desktop 用于 Kubernetes 控制平面的容器镜像
3. 将这些镜像（带匹配标签）克隆或镜像到您的自定义仓库。
4. 停止 Kubernetes 集群。
5. 配置 `KubernetesImagesRepository` 设置以指向您的自定义仓库。
6. 重启 Docker Desktop。
7. 使用 `docker ps` 命令验证 Kubernetes 集群正在使用自定义仓库镜像。

## 故障排除

- 如果 Kubernetes 无法启动，请确保 Docker Desktop 以足够的分配资源运行。检查**设置** > **资源**。
- 如果 `kubectl` 命令返回错误，请确认上下文已设置为 `docker-desktop`
   ```console
   $ kubectl config use-context docker-desktop
   ```
   如果您已启用该设置，则可以尝试检查 Kubernetes 系统容器的日志。
- 如果更新后遇到集群问题，请重置您的 Kubernetes 集群。重置 Kubernetes 集群可以通过将集群恢复到干净状态，清除可能导致问题的错误配置、损坏的数据或卡住的资源来帮助解决问题。如果问题仍然存在，您可能需要清理和清除数据，然后重启 Docker Desktop。
