---
title: 获取 Docker
description: 选择 Docker Desktop、Docker Sandboxes 或 Docker Engine，安装并验证是否正常工作。
---

# 获取 Docker

根据你的需求选择合适的 Docker 产品：

## Docker Desktop

[Docker Desktop](/desktop/) 是面向 Mac、Windows 和 Linux 的一站式开发环境。它包含 Docker Engine、Docker CLI、Docker Compose、Kubernetes 等所有你需要的工具。

**推荐给**：大多数开发者和团队

[安装 Docker Desktop](/desktop/setup/install/)

## Docker Engine

[Docker Engine](/engine/) 是开源的容器运行时，可以单独安装在 Linux 服务器上。

**推荐给**：生产服务器、CI/CD 环境、仅需要容器运行时的场景

[安装 Docker Engine](/engine/install/)

## Docker Sandboxes

Docker Sandboxes 提供了在隔离环境中运行容器的能力，特别适合运行 AI 智能体等需要安全隔离的场景。

[了解更多关于 Sandboxes](https://docs.docker.com/learn/content/run-your-first-sandbox/)

## 验证安装

安装完成后，运行以下命令验证 Docker 是否正常工作：

```bash
docker --version
docker run hello-world
```

如果看到 Docker 版本信息和 "Hello from Docker!" 消息，说明安装成功。
