---
title: Docker Offload v1 故障排除
description: 了解如何排除 Docker Offload v1 的问题。
---

# Docker Offload v1 故障排除

> **订阅：** Docker Offload 和 Docker Teams 或 Business 订阅  
> **要求：** Docker Desktop

Docker Offload v1 需要：

- 身份验证
- 活动的互联网连接
- 没有限制性代理或防火墙阻止到 Docker Cloud 的流量
- 对 Docker Offload v1 的访问权限
- Docker Desktop

Docker Desktop 使用 Docker Offload v1 在云中运行构建和容器。如果构建或容器无法运行、回退到本地或报告会话错误，请使用以下步骤来帮助解决问题。

如果 `docker offload start` 报告您没有访问 Docker Offload v1 的权限，或告诉您在设置中启用 Docker Offload，请参阅 [Docker Offload 命令报告错误](/offload/troubleshoot#docker-offload-commands-report-an-error)以了解**启用 Docker Offload** 设置与您的订阅如何交互。

1. 确保在 Docker Desktop 中启用了 Docker Offload：

   1. 打开 Docker Desktop 并登录。
   2. 转到**设置** > **Docker Offload**。
   3. 确保**启用 Docker Offload** 已切换为打开状态。

2. 使用以下命令检查连接是否处于活动状态：

   ```console
   $ docker offload status
   ```

3. 要获取更多信息，请运行以下命令：

   ```console
   $ docker offload diagnose
   ```

4. 如果您未连接，请启动新会话：

   ```console
   $ docker offload start
   ```

5. 使用 `docker login` 验证身份验证。

6. 如果需要，您可以注销然后重新登录：

   ```console
   $ docker logout
   $ docker login
   ```

7. 验证您的使用情况。有关更多信息，请参阅 [Docker Offload v1 使用情况](/offload/v1/usage)。
