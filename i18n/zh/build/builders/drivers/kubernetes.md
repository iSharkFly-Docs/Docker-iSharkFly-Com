---
title: Kubernetes 驱动程序
description: |-
  Kubernetes 驱动程序允许你在 Kubernetes 集群中运行 BuildKit。
  你可以使用 Buildx 连接到集群并在其中运行构建。
---

# Kubernetes 驱动程序

Kubernetes 驱动程序允许你将本地开发或 CI 环境连接到 Kubernetes 集群中的构建器，以访问更强大的计算资源，可选地支持多个原生架构。

## 概要

运行以下命令创建一个名为 `kube` 的新构建器，使用 Kubernetes 驱动程序：

```console
$ docker buildx create \
  --bootstrap \
  --name=kube \
  --driver=kubernetes \
  --driver-opt=[key=value,...]
```

下表描述了可以传递给 `--driver-opt` 的可用驱动程序特定选项：

| 参数                                       | 类型         | 默认值                                  | 描述                                                                                                                                                                                                          |
| ------------------------------------------ | ------------ | --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `image`                                    | String       |                                         | 设置用于运行 BuildKit 的镜像。                                                                                                                                                                                 |
| `namespace`                                | String       | 当前 Kubernetes 上下文中的命名空间       | 设置 Kubernetes 命名空间。                                                                                                                                                                                     |
| `default-load`                             | Boolean      | `false`                                 | 自动将镜像加载到 Docker Engine 镜像存储。                                                                                                                                                                       |
| `replicas`                                 | Integer      | 1                                       | 设置要创建的 Pod 副本数量。请参阅[扩展 BuildKit][1]                                                                                                                                                             |
| `requests.cpu`                             | CPU 单位     |                                         | 设置以 Kubernetes CPU 单位指定的请求 CPU 值。例如 `requests.cpu=100m` 或 `requests.cpu=2`                                                                                                                       |
| `requests.memory`                          | 内存大小     |                                         | 设置以字节或有效后缀指定的请求内存值。例如 `requests.memory=500Mi` 或 `requests.memory=4G`                                                                                                                      |
| `requests.ephemeral-storage`               | 存储大小     |                                         | 设置以字节或有效后缀指定的请求临时存储值。例如 `requests.ephemeral-storage=2Gi`                                                                                                                                 |
| `persistent-volume-claim.requests.storage` | 存储大小     |                                         | 设置持久卷声明的请求大小。设置后，Buildx 创建一个 `StatefulSet` 并将 BuildKit 构建缓存存储在声明中。例如 `persistent-volume-claim.requests.storage=20Gi`                                                        |
| `limits.cpu`                               | CPU 单位     |                                         | 设置以 Kubernetes CPU 单位指定的限制 CPU 值。例如 `requests.cpu=100m` 或 `requests.cpu=2`                                                                                                                       |
| `limits.memory`                            | 内存大小     |                                         | 设置以字节或有效后缀指定的限制内存值。例如 `requests.memory=500Mi` 或 `requests.memory=4G`                                                                                                                      |
| `limits.ephemeral-storage`                 | 存储大小     |                                         | 设置以字节或有效后缀指定的限制临时存储值。例如 `requests.ephemeral-storage=100M`                                                                                                                                |
| `buildkit-root-volume-memory`              | 内存大小     | 使用常规文件系统                         | 在内存支持的 `emptyDir` 卷上挂载 `/var/lib/buildkit`，`SizeLimit` 为该值。例如 `buildkit-root-folder-memory=6G`                                                                                                 |
| `nodeselector`                             | CSV 字符串   |                                         | 设置 Pod 的 `nodeSelector` 标签。请参阅[节点分配][2]。                                                                                                                                                          |
| `annotations`                              | CSV 字符串   |                                         | 在 `Deployment` 或 `StatefulSet` 和 Pod 上设置附加注释。                                                                                                                                                        |
| `labels`                                   | CSV 字符串   |                                         | 在 `Deployment` 或 `StatefulSet` 和 Pod 上设置附加标签。                                                                                                                                                        |
| `tolerations`                              | CSV 字符串   |                                         | 配置 Pod 的污点容忍。请参阅[节点分配][2]。                                                                                                                                                                      |
| `serviceaccount`                           | String       |                                         | 设置 Pod 的 `serviceAccountName`。                                                                                                                                                                              |
| `schedulername`                            | String       |                                         | 设置负责调度 Pod 的调度器。                                                                                                                                                                                      |
| `timeout`                                  | 时间         | `120s`                                  | 设置超时限制，确定 Buildx 在构建之前等待 Pod 配置的时间。                                                                                                                                                        |
| `rootless`                                 | Boolean      | `false`                                 | 以非 root 用户身份运行容器。请参阅 [rootless 模式][3]。                                                                                                                                                         |
| `loadbalance`                              | String       | `sticky`                                | 负载均衡策略（`sticky` 或 `random`）。如果设置为 `sticky`，则使用上下文路径的哈希值选择 Pod。                                                                                                                    |
| `qemu.install`                             | Boolean      | `false`                                 | 安装 QEMU 仿真以支持多平台。请参阅 [QEMU][4]。                                                                                                                                                                  |
| `qemu.image`                               | String       | `tonistiigi/binfmt:latest`              | 设置 QEMU 仿真镜像。请参阅 [QEMU][4]。                                                                                                                                                                          |

[1]: #扩展-buildkit
[2]: #节点分配
[3]: #rootless-模式
[4]: #qemu

## 扩展 BuildKit

Kubernetes 驱动程序的主要优势之一是你可以根据增加的构建负载上下扩展构建器副本的数量。扩展可使用以下驱动程序选项配置：

- `replicas=N`

  这会将 BuildKit Pod 的数量扩展到所需的大小。默认情况下，它只创建一个 Pod。增加副本数量可以让你利用集群中的多个节点。

- `requests.cpu`、`requests.memory`、`requests.ephemeral-storage`、`limits.cpu`、`limits.memory`、`limits.ephemeral-storage`

  这些选项允许[根据官方 Kubernetes 文档](https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/)请求和限制每个 BuildKit Pod 可用的资源。

例如，创建 4 个副本的 BuildKit Pod：

```console
$ docker buildx create \
  --bootstrap \
  --name=kube \
  --driver=kubernetes \
  --driver-opt=namespace=buildkit,replicas=4
```

列出 Pod，你会得到：

```console
$ kubectl -n buildkit get deployments
NAME    READY   UP-TO-DATE   AVAILABLE   AGE
kube0   4/4     4            4           8s

$ kubectl -n buildkit get pods
NAME                     READY   STATUS    RESTARTS   AGE
kube0-6977cdcb75-48ld2   1/1     Running   0          8s
kube0-6977cdcb75-rkc6b   1/1     Running   0          8s
kube0-6977cdcb75-vb4ks   1/1     Running   0          8s
kube0-6977cdcb75-z4fzs   1/1     Running   0          8s
```

此外，你可以使用 `loadbalance=(sticky|random)` 选项来控制有多个副本时的负载均衡行为。`random` 从节点池中选择随机节点，在副本之间提供均匀的工作负载分配。`sticky`（默认）尝试每次将多次执行的相同构建连接到同一节点，确保更好地使用本地缓存。

有关可扩展性的更多信息，请参阅 [`docker buildx create`](/reference/cli/docker/buildx/create#driver-opt) 的选项。

## 持久存储

设置 `persistent-volume-claim.requests.storage` 驱动程序选项以将 BuildKit 构建缓存存储在持久卷声明中，而不是 Pod 文件系统中。设置此选项时，Buildx 会创建一个 `StatefulSet` 而不是 `Deployment`。

如果你还设置了 `replicas`，每个副本都会获得自己的持久卷声明。这使得构建缓存在重启后对每个 Pod 保持本地。

例如，创建一个每个副本有 20 GiB 持久存储的构建器：

```console
$ docker buildx create \
  --bootstrap \
  --name=kube \
  --driver=kubernetes \
  --driver-opt=namespace=buildkit,replicas=4,persistent-volume-claim.requests.storage=20Gi
```

## 节点分配

Kubernetes 驱动程序允许你使用 `nodeSelector` 和 `tolerations` 驱动程序选项控制 BuildKit Pod 的调度。如果你想使用自定义调度器，还可以设置 `schedulername` 选项。

你可以使用 `annotations` 和 `labels` 驱动程序选项将附加元数据应用到托管构建器的 `Deployment` 或 `StatefulSet` 和 Pod。

`nodeSelector` 参数的值是以逗号分隔的键值对字符串，其中键是节点标签，值是标签文本。例如：`"nodeselector=kubernetes.io/arch=arm64"`

`tolerations` 参数是以分号分隔的污点列表。它接受与 Kubernetes 清单相同的值。每个 `tolerations` 条目指定污点键和值、运算符或效果。例如：`"tolerations=key=foo,value=bar;key=foo2,operator=exists;key=foo3,effect=NoSchedule"`

这些选项接受 CSV 分隔的字符串作为值。由于 shell 命令的引用规则，你必须将值用单引号括起来。你甚至可以将整个 `--driver-opt` 用单引号括起来，例如：

```console
$ docker buildx create \
  --bootstrap \
  --name=kube \
  --driver=kubernetes \
  '--driver-opt="nodeselector=label1=value1,label2=value2","tolerations=key=key1,value=value1"'
```

## 多平台构建

Kubernetes 驱动程序支持使用 QEMU 或利用节点的原生架构创建[多平台镜像](/build/building/multi-platform)。

### QEMU

与 `docker-container` 驱动程序一样，Kubernetes 驱动程序也支持使用 [QEMU](https://www.qemu.org/)（用户模式）为非原生平台构建镜像。包含 `--platform` 标志并指定要输出的平台。

例如，为 `amd64` 和 `arm64` 构建 Linux 镜像：

```console
$ docker buildx build \
  --builder=kube \
  --platform=linux/amd64,linux/arm64 \
  -t <user>/<image> \
  --push .
```

> [!WARNING]
>
> QEMU 对非原生平台执行完整的 CPU 仿真，这比原生构建慢得多。计算密集型任务（如编译和压缩/解压缩）可能会受到很大的性能影响。

使用自定义 BuildKit 镜像或在构建中调用非原生二进制文件可能需要你在创建构建器时使用 `qemu.install` 选项显式启用 QEMU：

```console
$ docker buildx create \
  --bootstrap \
  --name=kube \
  --driver=kubernetes \
  --driver-opt=namespace=buildkit,qemu.install=true
```

### 原生

如果你可以访问不同架构的集群节点，Kubernetes 驱动程序可以利用这些节点进行原生构建。为此，请使用 `docker buildx create` 的 `--append` 标志。

首先，创建明确支持单一架构的构建器，例如 `amd64`：

```console
$ docker buildx create \
  --bootstrap \
  --name=kube \
  --driver=kubernetes \
  --platform=linux/amd64 \
  --node=builder-amd64 \
  --driver-opt=namespace=buildkit,nodeselector="kubernetes.io/arch=amd64"
```

这将创建一个名为 `kube` 的 Buildx 构建器，包含一个名为 `builder-amd64` 的单个构建器节点。使用 `--node` 分配节点名称是可选的。如果不提供，Buildx 会生成一个随机节点名称。

请注意，Buildx 的节点概念与 Kubernetes 的节点概念不同。在这种情况下，Buildx 节点可以将相同架构的多个 Kubernetes 节点连接在一起。

创建 `kube` 构建器后，你现在可以使用 `--append` 将另一个架构引入。例如，添加 `arm64`：

```console
$ docker buildx create \
  --append \
  --bootstrap \
  --name=kube \
  --driver=kubernetes \
  --platform=linux/arm64 \
  --node=builder-arm64 \
  --driver-opt=namespace=buildkit,nodeselector="kubernetes.io/arch=arm64"
```

列出你的构建器会显示 `kube` 构建器的两个节点：

```console
$ docker buildx ls
NAME/NODE       DRIVER/ENDPOINT                                         STATUS   PLATFORMS
kube            kubernetes
  builder-amd64 kubernetes:///kube?deployment=builder-amd64&kubeconfig= running  linux/amd64*, linux/amd64/v2, linux/amd64/v3, linux/386
  builder-arm64 kubernetes:///kube?deployment=builder-arm64&kubeconfig= running  linux/arm64*
```

你现在可以通过在构建命令中同时指定这些平台来构建多架构 `amd64` 和 `arm64` 镜像：

```console
$ docker buildx build --builder=kube --platform=linux/amd64,linux/arm64 -t <user>/<image> --push .
```

你可以对想要支持的任意数量的架构重复 `buildx create --append` 命令。

## Rootless 模式

Kubernetes 驱动程序支持 rootless 模式。有关 rootless 模式如何工作及其要求的更多信息，请参阅 [Rootless Buildkit 文档](https://github.com/moby/buildkit/blob/master/docs/rootless.md)。

要在集群中启用它，可以使用 `rootless=true` 驱动程序选项：

```console
$ docker buildx create \
  --name=kube \
  --driver=kubernetes \
  --driver-opt=namespace=buildkit,rootless=true
```

这将创建没有 `securityContext.privileged` 的 Pod。

需要 Kubernetes 1.19 或更高版本。建议使用 Ubuntu 作为主机内核。

## 示例：在 Kubernetes 中创建 Buildx 构建器

本指南向你展示如何：

- 为 Buildx 资源创建命名空间
- 创建 Kubernetes 构建器
- 列出可用的构建器
- 使用 Kubernetes 构建器构建镜像

先决条件：

- 你有一个现有的 Kubernetes 集群。如果还没有，可以通过安装 [minikube](https://minikube.sigs.k8s.io/docs/) 来跟随操作。
- 你想要连接的集群可通过 `kubectl` 命令访问，如有必要，[适当设置](https://kubernetes.io/docs/tasks/access-application-cluster/configure-access-multiple-clusters/#set-the-kubeconfig-environment-variable) `KUBECONFIG` 环境变量。

1. 创建 `buildkit` 命名空间。

   创建单独的命名空间有助于将 Buildx 资源与集群中的其他资源分开。

   ```console
   $ kubectl create namespace buildkit
   namespace/buildkit created
   ```

2. 使用 Kubernetes 驱动程序创建新构建器：

   ```console
   $ docker buildx create \
     --bootstrap \
     --name=kube \
     --driver=kubernetes \
     --driver-opt=namespace=buildkit
   ```

   > [!NOTE]
   >
   > 记得在驱动程序选项中指定命名空间。

3. 使用 `docker buildx ls` 列出可用的构建器

   ```console
   $ docker buildx ls
   NAME/NODE                DRIVER/ENDPOINT STATUS  PLATFORMS
   kube                     kubernetes
     kube0-6977cdcb75-k9h9m                 running linux/amd64, linux/amd64/v2, linux/amd64/v3, linux/386
   default *                docker
     default                default         running linux/amd64, linux/386
   ```

4. 使用 `kubectl` 检查由构建驱动程序创建的运行中的 Pod。

   ```console
   $ kubectl -n buildkit get deployments
   NAME    READY   UP-TO-DATE   AVAILABLE   AGE
   kube0   1/1     1            1           32s

   $ kubectl -n buildkit get pods
   NAME                     READY   STATUS    RESTARTS   AGE
   kube0-6977cdcb75-k9h9m   1/1     Running   0          32s
   ```

   构建驱动程序在指定的命名空间（在本例中为 `buildkit`）中在集群上创建必要的资源，同时在本地保留驱动程序配置。

5. 在运行 Buildx 命令时包含 `--builder` 标志来使用新构建器。例如：

   ```console
   # 将 <registry> 替换为你的 Docker 用户名
   # 将 <image> 替换为你想要构建的镜像名称
   docker buildx build \
     --builder=kube \
     -t <registry>/<image> \
     --push .
   ```

就是这样：你现在已经使用 Buildx 从 Kubernetes Pod 构建了一个镜像。

## 延伸阅读

有关 Kubernetes 驱动程序的更多信息，请参阅 [buildx 参考](/reference/cli/docker/buildx/create#driver)。
