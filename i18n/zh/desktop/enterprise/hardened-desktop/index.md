---
title: 强化版 Docker Desktop
description: 帮助组织在不影响生产力的情况下保护开发者环境的安全功能
---

# 强化版 Docker Desktop

> **订阅：** 企业版  
> **适用对象：** 管理员

强化版 Docker Desktop 提供了一系列安全功能，旨在在不影响生产力或开发者体验的情况下加固开发者环境。

通过强化版 Docker Desktop，您可以强制执行严格的安全策略，防止开发者和容器绕过组织控制。您还可以增强容器隔离，以防范诸如可能突破 Docker Desktop Linux 虚拟机或底层主机系统的恶意负载等安全威胁。

## 谁应该使用强化版 Docker Desktop？

强化版 Docker Desktop 非常适合注重安全的组织，这些组织具有以下特点：

- 不向开发者的机器提供 root 或管理员访问权限
- 希望集中控制 Docker Desktop 配置
- 必须满足特定的合规要求

## 强化版 Docker Desktop 的工作原理

强化版 Docker Desktop 的功能既可以独立工作，也可以协同工作，以创建纵深防御的安全策略。它们在多个层面保护开发者工作站免受攻击，包括 Docker Desktop 配置、容器镜像管理和容器运行时安全：

- 注册中心访问管理和镜像访问管理可防止访问未经授权的容器注册中心和镜像类型，减少接触恶意负载的风险
- 增强容器隔离在 Linux 用户命名空间内以非 root 权限运行容器，限制恶意容器的影响
- 气隙容器允许您为容器配置网络限制，防止恶意容器访问您组织的内部网络资源
- 命名空间访问控制组织成员是否可以将内容推送到其个人 Docker Hub 命名空间，防止意外将镜像发布到已批准位置之外
- 设置管理锁定 Docker Desktop 配置以强制执行公司策略，防止开发者有意或无意地引入不安全的设置

## 后续步骤

探索强化版 Docker Desktop 功能，了解它们如何增强您组织的安全态势：

- [设置管理](/desktop/enterprise/hardened-desktop/settings-management/)：了解设置管理如何保护您的开发者工作流程。
- [增强容器隔离](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/)：了解增强容器隔离如何防止容器攻击。
- [注册中心访问管理](/desktop/enterprise/hardened-desktop/registry-access-management)：控制开发者在使用 Docker Desktop 时可以访问的注册中心。
- [镜像访问管理](/desktop/enterprise/hardened-desktop/image-access-management)：控制开发者可以从 Docker Hub 拉取的镜像。
- [气隙容器](/desktop/enterprise/hardened-desktop/air-gapped-containers)：限制容器访问不需要的网络资源。
- [命名空间访问](/desktop/enterprise/hardened-desktop/namespace-access)：控制组织成员是否可以将内容推送到其个人命名空间。
