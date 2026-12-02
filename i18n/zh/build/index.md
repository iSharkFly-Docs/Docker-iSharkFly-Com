---
title: Docker Build
description: 了解 Docker Build 的概述，了解如何打包和捆绑您的代码并将其交付到任何地方
---

# Docker Build

Docker Build 是 Docker Engine 中使用最广泛的功能之一。每当您创建镜像时，都在使用 Docker Build。构建是软件开发生命周期的关键部分，允许您打包和捆绑代码并将其交付到任何地方。

Docker Build 不仅仅是一个用于构建镜像的命令，它也不仅仅是打包代码。它是一个完整的工具和功能生态系统，不仅支持常见的工作流任务，还为更复杂和高级的场景提供支持。

## 探索文档

- [打包您的软件](/build/concepts/overview)：构建和打包您的应用程序，使其可以在任何地方运行：本地或云端。
- [多阶段构建](/build/building/multi-stage)：通过最少的依赖项保持镜像小巧和安全。
- [多平台镜像](/build/building/multi-platform)：在不同的计算机架构上无缝构建、推送、拉取和运行镜像。
- [BuildKit](/build/buildkit/)：探索 BuildKit，这是开源的构建引擎。
- [构建驱动程序](/build/builders/drivers/)：配置在何处以及如何运行构建。
- [Docker Build Cloud](/build-cloud/)：在具有共享缓存的托管云构建器上运行构建。
- [导出器](/build/exporters/)：导出您喜欢的任何构件，不仅仅是 Docker 镜像。
- [构建缓存](/build/cache/)：避免不必要地重复执行昂贵的操作，例如软件包安装。
- [Bake](/build/bake/)：使用 Bake 编排您的构建。
- [CLI 参考](/reference/cli/docker/buildx/)：查找用于构建镜像和管理构建器的 Buildx 命令和选项。
