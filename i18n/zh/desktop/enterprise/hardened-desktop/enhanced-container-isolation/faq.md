---
title: 增强容器隔离常见问题
description: 关于增强容器隔离的常见问题
outline:
  - 2
  - 2
---

# 增强容器隔离常见问题

> **订阅版本：** 商业版  
> **适用对象：** 管理员

本页面回答了主文档中未涵盖的关于增强容器隔离（ECI）的常见问题。

## 启用 ECI 时，我需要改变使用 Docker 的方式吗？

不需要。ECI 在后台自动工作，创建更安全的容器。您可以继续使用所有现有的 Docker 命令、工作流和开发工具，无需任何更改。

## 所有容器工作负载都能与 ECI 良好配合吗？

大多数容器工作负载在启用 ECI 时都能正常运行。但是，一些需要特定内核级访问的高级工作负载可能无法工作。有关哪些工作负载受影响的详细信息，请参阅 [ECI 限制](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/limitations)。

## 为什么不直接限制 `--privileged` 标志的使用？

特权容器用于合法目的，如 Docker-in-Docker、Kubernetes-in-Docker 和访问硬件设备。ECI 提供了更好的解决方案，允许这些高级工作负载安全运行，同时防止它们破坏 Docker Desktop VM。

## ECI 是否影响容器性能？

ECI 对容器性能的影响极小。唯一的例外是执行许多 `mount` 和 `umount` 系统调用的容器，因为 Sysbox 运行时会检查这些调用以确保安全。大多数开发工作负载看不到明显的性能差异。

## 在启用 ECI 时，我可以覆盖容器运行时吗？

不可以。当启用 ECI 时，所有容器都使用 Sysbox 运行时，无论任何 `--runtime` 标志如何：

```console
$ docker run --runtime=runc alpine echo "test"
# 这仍然使用 sysbox-runc，而不是 runc
```

`--runtime` 标志被忽略，以防止用户通过在 Docker Desktop VM 中以真正的 root 身份运行容器来绕过 ECI 安全性。

## ECI 是否保护在启用它之前创建的容器？

不保护。ECI 仅保护在启用后创建的容器。在启用 ECI 之前删除现有容器：

```console
$ docker stop $(docker ps -q)
$ docker rm $(docker ps -aq)
```

有关更多详细信息，请参阅[启用增强容器隔离](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/enable-eci)。

## ECI 保护哪些容器？

ECI 保护因容器类型和 Docker Desktop 版本而异：

### 始终受保护

- 使用 `docker run` 和 `docker create` 创建的容器
- 使用 `docker-container` 构建驱动程序的容器
- 使用 `kind` 供应商的 Kubernetes

### 平台相关

- Docker Build：在 Docker Desktop for Mac、Linux 和具有 Hyper-V 后端的 Windows 中受保护

### 不受保护

- Docker Extensions
- Docker Debug 容器
- 使用 `kubeadm` 供应商的 Kubernetes

有关完整详细信息，请参阅 [ECI 限制](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/limitations)。

## 在启用 ECI 时，我可以挂载 Docker 套接字吗？

默认情况下，不可以。ECI 出于安全考虑阻止 Docker 套接字绑定挂载。但是，您可以为像 Testcontainers 这样的受信任镜像配置例外。

有关配置详细信息，请参阅[配置 Docker 套接字例外](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/config)。

## ECI 限制哪些绑定挂载？

ECI 限制 Docker Desktop VM 目录的绑定挂载，但允许在 Docker Desktop 设置中配置的宿主机目录挂载。
