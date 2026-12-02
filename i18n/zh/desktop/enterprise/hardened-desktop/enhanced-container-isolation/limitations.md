---
title: 增强容器隔离限制
description: 增强容器隔离的已知限制和平台特定注意事项
outline:
  - 2
  - 3
---

# 增强容器隔离限制

> **订阅版本：** 商业版  
> **适用对象：** 管理员

增强容器隔离具有一些平台特定的限制和功能约束。了解这些限制有助于您规划安全策略并设置适当的期望。

## WSL 2 安全注意事项

> [!NOTE]
>
> Docker Desktop 需要 WSL 2 版本 2.1.5 或更高版本。但是，WSL 2 后端上的增强容器隔离（ECI）需要 WSL 版本 2.6 或更高版本，因为 ECI 依赖于至少 6.3.0 的 Linux 内核版本。使用 WSL 2.1.5-2.5 的用户可以运行 Docker Desktop，但无法启用 ECI。WSL 2.6+ 包含内核版本 6.6。使用 `wsl --version` 检查您的版本，如果需要，使用 `wsl --update` 更新。

增强容器隔离根据您的 Windows 后端配置提供不同的安全级别。

下表比较了 WSL 2 上的 ECI 和 Hyper-V 上的 ECI：

| 安全功能                                   | WSL 上的 ECI   | Hyper-V 上的 ECI   | 注释               |
| -------------------------------------------------- | ------------ | ---------------- | --------------------- |
| 强化容器安全                         | 是          | 是              | 使恶意容器工作负载更难突破 Docker Desktop Linux VM 和宿主机。 |
| Docker Desktop Linux VM 防止用户访问 | 否           | 是              | 在 WSL 上，用户可以直接访问 Docker Engine 或绕过 Docker Desktop 安全设置。 |
| Docker Desktop Linux VM 拥有专用内核     | 否           | 是              | 在 WSL 上，Docker Desktop 无法保证内核级配置的完整性。 |

WSL 2 安全差距包括：

- 直接 VM 访问：用户可以通过直接访问 VM 来绕过 Docker Desktop 安全性：`wsl -d docker-desktop`。这使用户可以获得 root 访问权限来修改 Docker Engine 设置并绕过设置管理配置。
- 共享内核漏洞：所有 WSL 2 发行版共享同一个 Linux 内核实例。其他 WSL 发行版可以修改影响 Docker Desktop 安全性的内核设置。

### 建议

使用 Hyper-V 后端以获得最大安全性。WSL 2 提供更好的性能和资源利用率，但提供的安全隔离性降低。

## 不支持 Windows 容器

ECI 仅适用于 Linux 容器（Docker Desktop 的默认模式）。不支持原生 Windows 容器模式。

## Docker Build 保护因情况而异

Docker Build 保护取决于驱动程序和 Docker Desktop 版本：

| 构建驱动 | 保护 | 版本要求 |
|:------------|:-----------|:---------------------|
| `docker`（默认） | 受保护 | Docker Desktop 4.30 及更高版本（WSL 2 除外） |
| `docker`（旧版） | 不受保护 | Docker Desktop 4.30 之前的版本 |
| `docker-container` | 始终受保护 | 所有 Docker Desktop 版本 |

以下 Docker Build 功能不能与 ECI 一起工作：

- `docker build --network=host`
- Docker Buildx 权限：`network.host`、`security.insecure`

### 建议

对需要这些功能的构建使用 `docker-container` 构建驱动程序：

```console
$ docker buildx create --driver docker-container --use
$ docker buildx build --network=host .
```

## Kubeadm 模式下的 Docker Desktop Kubernetes 不受保护

当与旧版 Kubeadm 供应商一起使用时，集成的 Kubernetes 功能不能从 ECI 保护中受益。恶意或特权 Pod 可以破坏 Docker Desktop VM 并绕过安全控制。

### 建议

使用 Docker Desktop Kubernetes `kind` 供应商（参见[集群供应方法](/desktop/use-desktop/kubernetes#cluster-provisioning-method)）。在此模式下，并且在启用 ECI 的情况下，每个 Kubernetes 节点都在受 ECI 保护的容器中运行，提供与 Docker Desktop VM 的更强隔离。`kind` 供应商也更快，并允许多节点 Kubernetes 集群。

## 未受保护的容器类型

这些容器类型目前不能从 ECI 保护中受益：

- Docker Extensions：扩展容器在没有 ECI 保护的情况下运行
- Kubernetes pods：当使用 Docker Desktop 的集成 Kubernetes 与旧的 Kubeadm 供应商时。

### 建议

在安全敏感环境中仅使用来自受信任来源的扩展。

## 全局命令限制

命令列表适用于所有被允许挂载 Docker 套接字的容器。您不能为每个容器镜像配置不同的命令限制。

## 不支持仅限本地的镜像

您不能允许任意仅限本地的镜像（不在注册表中的镜像）挂载 Docker 套接字，除非它们是：

- 从允许的基础镜像派生的（使用 `allowDerivedImages: true`）
- 使用通配符白名单（`"*"`，Docker Desktop 4.36 及更高版本）

## 不支持的 Docker 命令

这些 Docker 命令尚不支持命令列表限制：

- `compose`：Docker Compose 命令
- `dev`：开发环境命令
- `extension`：Docker Extensions 管理
- `feedback`：Docker 反馈提交
- `init`：Docker 初始化命令
- `manifest`：镜像清单管理
- `plugin`：插件管理
- `sbom`：软件物料清单
- `scout`：Docker Scout 命令
- `trust`：镜像信任管理

## 性能注意事项

### 派生镜像影响

启用 `allowDerivedImages: true` 会为镜像验证增加大约 1 秒的容器启动时间。

### 注册表依赖

- Docker Desktop 定期从注册表获取镜像摘要以进行验证
- 初始容器启动需要注册表访问以验证允许的镜像
- 网络连接问题可能导致容器启动延迟

### 镜像摘要验证

当允许的镜像在注册表中更新时，本地容器可能会意外被阻止，直到您刷新本地镜像：

```console
$ docker image rm <image>
$ docker pull <image>
```

## 生产兼容性

### 容器行为差异

大多数容器在有或没有 ECI 的情况下运行相同。但是，一些高级工作负载可能表现不同：

- 需要加载内核模块的容器
- 修改全局内核设置（BPF、sysctl）的工作负载
- 期望特定权限提升行为的应用程序
- 需要直接硬件设备访问的工具

在生产部署之前，在开发环境中使用 ECI 测试高级工作负载以确保兼容性。

### 运行时注意事项

与生产中的标准 OCI runc 运行时相比，使用 Sysbox 运行时（使用 ECI）的容器可能存在细微差异。这些差异通常仅影响特权或系统级操作。
