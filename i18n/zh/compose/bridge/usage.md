---
title: 使用默认的 Compose Bridge 转换
description: 了解如何使用默认的 Compose Bridge 转换将 Compose 文件转换为 Kubernetes 清单
---

# 使用默认的 Compose Bridge 转换

> **要求：** Docker Desktop 4.43.0 及更高版本

Compose Bridge 包含一个内置转换功能，可以自动将你的 Compose 配置转换为一组 Kubernetes 清单。

根据你的 `compose.yaml` 文件，它会生成：

- 一个[命名空间](https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/)，以便所有资源都被隔离，不会与其他部署的资源冲突。
- 一个[配置映射](https://kubernetes.io/docs/concepts/configuration/configmap/)，为 Compose 应用程序中的每个[配置](/reference/compose-file/configs)资源提供一个条目。
- 应用程序服务的[部署](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)。这确保在 Kubernetes 集群中维护指定数量的应用程序实例。
- 服务公开的端口的[服务](https://kubernetes.io/docs/concepts/services-networking/service/)，用于服务间通信。
- 服务发布的端口的[服务](https://kubernetes.io/docs/concepts/services-networking/service/)，类型为 `LoadBalancer`，以便 Docker Desktop 也会在主机上公开相同的端口。
- [网络策略](https://kubernetes.io/docs/concepts/services-networking/network-policies/)来复制 `compose.yaml` 文件中定义的网络拓扑。
- 卷的[持久卷声明](https://kubernetes.io/docs/concepts/storage/persistent-volumes/)，使用 `hostpath` 存储类，以便 Docker Desktop 管理卷创建。
- [Secrets](https://kubernetes.io/docs/concepts/configuration/secret/)，包含你编码的密钥。这是为在测试环境中本地使用而设计的。

它还提供了一个专用于 Docker Desktop 的 Kustomize 覆盖层，包括：
 - 需要在主机上公开端口的服务的 `Loadbalancer`。
 - 一个 `PersistentVolumeClaim`，使用 Docker Desktop 存储供应器 `desktop-storage-provisioner` 来更有效地处理卷供应。
 - 一个 `Kustomization.yaml` 文件来链接所有资源。

如果你的 Compose 文件为服务定义了 `models` 部分，Compose Bridge 会自动配置你的部署，以便你的服务可以通过 Docker Model Runner 定位和使用其模型。

对于每个声明的模型，转换会注入两个环境变量：

- `<MODELNAME>_URL`：为该模型提供服务的 Docker Model Runner 端点
- `<MODELNAME>_MODEL`：模型的名称或标识符

你可以选择使用 `endpoint_var` 和 `model_var` 来自定义这些变量名称。

默认转换生成两个不同的覆盖层 - 一个用于使用本地 Docker Model Runner 实例的 Docker Desktop，另一个是 `model-runner` 覆盖层，包含所有相关的 Kubernetes 资源以在 Pod 中部署 Docker Model Runner。

| 环境           | 端点                                            |
| -------------- | ----------------------------------------------- |
| Docker Desktop | `http://host.docker.internal:12434/engines/v1/` |
| Kubernetes     | `http://model-runner/engines/v1/`               |


有关更多详细信息，请参阅[使用 Model Runner](/compose/bridge/use-model-runner)。

## 使用默认的 Compose Bridge 转换

要使用默认转换转换你的 Compose 文件：

```console
$ docker compose bridge convert
```

Compose 会在当前目录中查找 `compose.yaml` 文件并生成 Kubernetes 清单。

示例输出：

```console
$ docker compose -f compose.yaml bridge convert
Kubernetes resource backend-deployment.yaml created
Kubernetes resource frontend-deployment.yaml created
Kubernetes resource backend-expose.yaml created
Kubernetes resource frontend-expose.yaml created
Kubernetes resource 0-my-project-namespace.yaml created
Kubernetes resource default-network-policy.yaml created
Kubernetes resource backend-service.yaml created
Kubernetes resource frontend-service.yaml created
Kubernetes resource kustomization.yaml created
Kubernetes resource backend-deployment.yaml created
Kubernetes resource frontend-deployment.yaml created
Kubernetes resource backend-service.yaml created
Kubernetes resource frontend-service.yaml created
Kubernetes resource kustomization.yaml created
Kubernetes resource model-runner-configmap.yaml created
Kubernetes resource model-runner-deployment.yaml created
Kubernetes resource model-runner-service.yaml created
Kubernetes resource model-runner-volume-claim.yaml created
Kubernetes resource kustomization.yaml created
```

所有生成的文件都存储在项目的 `/out` 目录中。

## 部署生成的清单

> [!IMPORTANT]
>
> 在部署 Compose Bridge 转换之前，请确保你已经在 Docker Desktop 中[启用了 Kubernetes](/desktop/settings-and-maintenance/settings#kubernetes)。

生成清单后，将它们部署到本地 Kubernetes 集群：

```console
$ kubectl apply -k out/overlays/desktop/
```

> [!TIP]
>
> 你可以从 Compose 文件查看器将 Compose 项目转换并部署到 Kubernetes 集群。
> 
> 确保你已登录到 Docker 账户，导航到**容器**视图中的容器，在右上角选择**查看配置**，然后选择**转换并部署到 Kubernetes**。

## 其他命令

转换位于另一个目录中的 `compose.yaml` 文件：

```console
$ docker compose -f <path-to-file>/compose.yaml bridge convert
```

要查看所有可用的标志，请运行：

```console
$ docker compose bridge convert --help
```

## 下一步？

- [探索如何自定义 Compose Bridge](/compose/bridge/customize)
- [使用 Model Runner](/compose/bridge/use-model-runner)。
