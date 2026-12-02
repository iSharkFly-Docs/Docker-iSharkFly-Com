---
title: Gordon 的功能
description: 了解 Gordon 能做什么以及它可以访问的工具
---

# Gordon 的功能

> **要求：** Docker Desktop [4.74.0](/desktop/release-notes#4740) 或更高版本

Gordon 结合多种功能来处理 Docker 工作流。本页解释 Gordon
能做什么以及它使用的工具。

## 核心功能

Gordon 使用五种功能代表您执行操作：

- 用于特定 Docker 任务的专门子代理
- 运行命令的 Shell 访问
- 读写文件的文件系统访问
- Docker 文档和最佳实践的知识库
- 获取外部资源的 Web 访问

## 内部架构

Gordon 使用一个处理大多数任务的主代理，以及用于特定工作流的专门子代理：

- **主代理**：处理所有 Docker 操作、软件开发、容器化和一般开发任务
- **DHI 迁移子代理**：用于将 Dockerfile 迁移到 Docker 加固镜像的专门处理程序

主代理处理：

- 创建 Docker 资产（Dockerfile、compose.yaml、.dockerignore）
- 优化 Dockerfile 以减小镜像大小并提高构建性能
- 运行 Docker 命令（ps、logs、exec、build、compose）
- 调试容器问题和分析配置
- 跨多种编程语言编写和审查代码
- 一般开发问题和任务

当您请求 DHI 迁移时，Gordon 会自动委托给 DHI 迁移子代理。

## Shell 访问

Gordon 在您批准后在您的环境中执行 shell 命令。
这包括 Docker CLI 命令、系统实用程序和应用程序特定工具。

Gordon 可能运行的示例命令：

```console
$ docker ps
$ docker logs container-name
$ docker exec -it container-name bash
$ grep "error" app.log
```

命令以您的用户权限运行。除非您明确授权，否则 Gordon 无法访问 `sudo`。

## 文件系统访问

Gordon 读取和写入您系统上的文件。它可以分析 Dockerfile、读取配置文件、
扫描目录和解析日志，这些都不需要批准。写入文件需要您的批准。

工作目录设置文件操作的默认上下文，但 Gordon 可以在需要时
访问此目录之外的文件。

## 知识库

Gordon 使用检索增强生成来访问 Docker 文档、最佳实践、故障排除程序
和安全建议。这使 Gordon 能够准确回答问题、解释错误，
并建议遵循 Docker 指南的解决方案。

## Web 访问

Gordon 获取外部 Web 资源以查找错误消息、包版本和框架文档。
这在调试需要 Docker 自身文档之外上下文的问题时很有帮助。

Gordon 无法访问经过身份验证或私有的资源，外部请求有速率限制。

## 与其他工具配合使用

Gordon 通过专注于 Docker 工作流来补充通用 AI 编码助手。
使用 Cursor 或 GitHub Copilot 等工具处理应用程序代码和重构，
使用 Gordon 处理容器化、部署配置和 Docker 操作。
它们可以很好地配合使用。
