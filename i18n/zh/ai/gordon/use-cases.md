---
title: Gordon 使用场景和示例
description: 常见 Docker 工作流的示例提示
---

# Gordon 使用场景和示例

> **要求：** Docker Desktop [4.74.0](/desktop/release-notes#4740) 或更高版本

Gordon 通过自然对话处理 Docker 工作流。在 Docker Desktop 中，
Gordon 可从侧边栏访问进行开放式会话，也可从容器、镜像、构建和卷等
视图中的上下文入口点访问。从这些视图中选择 Gordon 会打开一个
预加载了您正在查看的项目上下文的对话。您也可以在 CLI 中使用
`docker ai` 提出相同的问题。

## 调试失败的容器

您在容器视图中，一个容器已崩溃或行为异常。从容器行打开 Gordon
来询问该容器的状态和配置：

- "为什么这个容器退出了？"
- "这个容器设置了哪些环境变量？"
- "这个容器运行了多长时间？"
- "这个容器应用了哪些安全设置？"

从 CLI：

```console
$ docker ai "为什么我的 postgres 容器在启动时崩溃？"
```

## 调试失败的构建

您在构建视图中查看一个失败或比预期慢的构建。从构建打开 Gordon
来检查 Dockerfile、构建参数和缓存行为：

- "为什么这个构建失败了？"
- "我如何改进这个构建的缓存使用？"
- "使用了哪些 Dockerfile 指令？"
- "使用了哪些构建参数？"

从 CLI：

```console
$ docker ai "我的构建在 pip install 步骤失败了，出了什么问题？"
```

## 检查镜像

您在镜像视图中，想在运行镜像之前了解其中的内容，或者想评估一个基础镜像：

- "如何在 CLI 中运行这个镜像？"
- "配置了哪些环境变量？"
- "配置了什么入口点？"
- "这个镜像的基础架构是什么？"
- "有没有这个镜像的更轻量版本？"

从 CLI：

```console
$ docker ai "比较我的 python:3.12 镜像和 python:3.12-slim"
```

## 管理卷和资源

从卷视图，向 Gordon 询问存储了什么、哪些容器使用某个卷，
或如何清理。从任何视图，使用 Gordon 侧边栏检查您的整体环境：

- "哪些容器正在使用这个卷？"
- "显示我所有容器及其状态"
- "Docker 使用了多少磁盘空间？"
- "按大小列出我的镜像"

从 CLI：

```console
$ docker ai "清理所有未使用的 Docker 资源"
```

## 构建和容器化

对于新项目，从 Gordon 侧边栏开始对话，或从您的项目目录通过
`docker ai` 开始。Gordon 读取您的工作目录并提议正确的文件：

- "容器化我的 Node.js 应用"
- "为我的技术栈创建 docker-compose"
- "使用 Postgres 和 Redis 设置开发环境"

从 CLI：

```console
$ cd ~/my-project
$ docker ai "为这个应用创建 Dockerfile"
```

## 开发和优化

请 Gordon 审查和改进现有的 Dockerfile 或服务定义。
您可以从镜像视图（对于已构建的镜像）开始，或从带有项目上下文的
Gordon 侧边栏开始：

- "优化这个 Dockerfile"
- "为我的服务添加健康检查"
- "使我的 Dockerfile 更安全"

从 CLI：

```console
$ docker ai "评价我的 Dockerfile 并提出改进建议"
```

## 学习 Docker

对于概念性问题，使用 Gordon 侧边栏或 CLI。Gordon 基于您的环境解释
概念，而不是给出通用答案：

- "什么是 Docker 卷？"
- "解释多阶段构建"
- "Docker 中的网络如何工作？"

从 CLI：

```console
$ docker ai "Dockerfile 中 COPY 和 ADD 有什么区别？"
```

## 编写有效的提示

要具体：

- 包含相关上下文："我的 postgres 容器"而不是"数据库"
- 说明您的目标："使我的构建更快"而不是"优化"
- 调试时包含错误消息

当您描述想要实现什么而不是如何做时，Gordon 效果最好。Gordon 在
对话中保持上下文，因此您可以跟进澄清或提出相关问题，
而无需重复自己。

### 工作目录上下文

在 CLI 中使用 `docker ai` 时，Gordon 使用您当前的工作目录
作为文件操作的默认上下文。在启动 Gordon 之前切换到您的项目目录，
以确保它可以访问正确的文件：

```console
$ cd ~/my-project
$ docker ai "审查我的 Dockerfile"
```

您也可以使用 `-C` 标志覆盖工作目录。详情请参阅
[通过 CLI 使用 Gordon](/ai/gordon/how-to/cli#working-directory)。
