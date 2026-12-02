---
title: Docker Offload v1 快速入门
description: 了解如何使用 Docker Offload v1 在云中构建和运行容器镜像。
---

# Docker Offload v1 快速入门

> **订阅：** Docker Offload 和 Docker Teams 或 Business 订阅  
> **要求：** Docker Desktop

[Docker Offload v1](/offload/v1/core-concepts) 让您在云中构建和运行容器，同时使用本地 Docker Desktop 工具和工作流程。这意味着更快的构建、访问云资源和无缝的开发体验。

本快速入门涵盖了开发者开始使用 Docker Offload v1 所需的步骤。

> [!NOTE]
>
> 如果您是组织所有者，要开始使用，您必须<a href="https://www.docker.com/pricing/contact-sales/" id="dkr_docs_cs_offload_quickstart" class="link" rel="noopener">联系销售</a>并为您的组织订阅使用 Docker Offload v1。订阅后，请参阅[管理 Docker 产品](/accounts/organization/manage/manage-products)以了解如何为组织中的开发者管理访问权限。


## 先决条件

- 您必须安装 [Docker Desktop](/desktop/)。Docker 建议使用最新版本的 Docker Desktop 以访问 Docker Offload v1 中的最新功能和改进。
- 您必须拥有 Docker Business 订阅和 Docker Offload v1 订阅。

## 步骤 1：验证对 Docker Offload v1 的访问权限

要访问 Docker Offload v1，您必须是订阅了 Docker Offload v1 的组织的成员。作为开发者，您可以通过检查 Docker Offload 切换开关是否出现在 Docker Desktop 仪表板标题中来验证这一点。

1. 启动 Docker Desktop 并登录。
2. 在 Docker Desktop 仪表板标题中，查找 Docker Offload 切换开关。

![Offload 切换开关](/assets/offload/v1/images/offload-toggle.png)

如果您看到 Docker Offload 切换开关，则表示您有权访问 Docker Offload v1，可以继续下一步。如果您没有看到 Docker Offload 切换开关，请检查 Docker Offload 是否在您的 [Docker Desktop 设置](/offload/v1/configuration)中被禁用，然后联系您的管理员以验证您的组织是否订阅了 Docker Offload v1 以及他们是否为您的组织启用了访问权限。

## 步骤 2：启动 Docker Offload v1

您可以从 CLI 或 Docker Desktop 仪表板的标题中启动 Docker Offload v1。以下步骤描述了如何使用 CLI 启动 Docker Offload v1。

1. 启动 Docker Desktop 并登录。
2. 打开终端并运行以下命令以启动 Docker Offload v1：

   ```console
   $ docker offload start
   ```

   > [!TIP]
   >
   > 要了解有关 Docker Offload v1 CLI 命令的更多信息，请参阅 [Docker Offload CLI 参考](/reference/cli/docker/offload/)。

3. 如果您是有权访问 Docker Offload v1 的多个组织的成员，您可以选择一个配置文件。您的使用情况与所选配置文件的组织相关联。


当 Docker Offload v1 启动时，您会在 Docker Desktop 仪表板标题中看到一个云图标 (![Offload 模式图标](/assets/offload/v1/images/cloud-mode.png))，Docker Desktop 仪表板显示为紫色。您可以在终端中运行 `docker offload status` 以检查 Docker Offload v1 的状态。

## 步骤 3：使用 Docker Offload v1 运行容器

启动 Docker Offload v1 后，Docker Desktop 连接到一个安全的云环境，该环境镜像您的本地体验。当您运行构建或容器时，它们会在远程执行，但行为就像本地的一样。

要验证 Docker Offload v1 是否正常工作，请运行一个容器：

```console
$ docker run --rm hello-world
```

如果 Docker Offload v1 正常工作，您会在终端输出中看到 `Hello from Docker!`。

## 步骤 4：监控您的 Offload 会话

当 Docker Offload v1 启动并且您已启动会话（例如，您已运行一个容器）时，您可以在 Docker Desktop 仪表板页脚中沙漏图标 (![Offload 会话持续时间](/assets/offload/v1/images/hourglass-icon.png)) 旁边看到当前会话持续时间估计。

此外，当 Docker Offload v1 启动时，您可以通过在 Docker Desktop 仪表板的左侧导航中选择 **Docker Offload** > **Insights** 来查看详细的会话信息。

## 步骤 5：停止 Docker Offload v1

如果您不响应 Docker Desktop 仪表板中出现的定期提示，Docker Offload v1 会自动[空闲](/offload/v1/core-concepts#session-management-and-idle-state)。您可以随时停止 Docker Offload v1 会话。要停止 Docker Offload v1：

```console
$ docker offload stop
```

当您停止 Docker Offload v1 时，云环境会终止，所有正在运行的容器和镜像都会被删除。当 Docker Offload v1 空闲了 5 分钟后，环境也会终止，所有正在运行的容器和镜像都会被删除。

要再次启动 Docker Offload v1，请运行 `docker offload start` 命令。
