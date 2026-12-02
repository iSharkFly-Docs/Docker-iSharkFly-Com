---
title: Compose 文件参考
description: 查找用于定义多容器应用程序的 Docker Compose 文件格式的最新推荐版本。
outline:
  - 2
  - 4
---

# Compose 文件参考

> **Docker Compose 新手?**
>
> 查找有关 [Docker Compose 的关键功能和用例](/compose/intro/features-uses) 的更多信息,或[尝试快速入门指南](/compose/gettingstarted)。

Compose 规范是 Compose 文件格式的最新和推荐版本。它帮助您定义一个 [Compose 文件](/compose/intro/compose-application-model),用于配置 Docker 应用程序的服务、网络、卷等。

旧版本 2.x 和 3.x 的 Compose 文件格式已合并到 Compose 规范中。它在 Docker Compose CLI 的 1.27.0 及更高版本(也称为 Compose v2)中实现。

Docker 文档上的 Compose 规范是 Docker Compose 的实现。如果您希望实现自己的 Compose 规范版本,请参阅 [Compose 规范仓库](https://github.com/compose-spec/compose-spec)。

使用以下链接导航到 Compose 规范的关键部分。

- [Services 顶级元素](/reference/compose-file/services): 探索 Compose 的所有服务属性。
- [容器规范](/reference/compose-file/container-spec): 查找服务、作业和初始化容器共享的属性。
- [工作负载规范](/reference/compose-file/workload-spec): 查找服务和作业共享的属性。
- [Networks 顶级元素](/reference/compose-file/networks): 查找 Compose 的所有网络属性。
- [Volumes 顶级元素](/reference/compose-file/volumes): 探索 Compose 的所有卷属性。
- [Include 顶级元素](/reference/compose-file/include): 通过包含其他 Compose 文件来重用和模块化 Compose 配置。
- [Configs 顶级元素](/reference/compose-file/configs): 了解 Compose 中的配置。
- [Secrets 顶级元素](/reference/compose-file/secrets): 了解 Compose 中的密钥。
- [Jobs 顶级元素](/reference/compose-file/jobs): 按需或按计划运行容器直到完成。
