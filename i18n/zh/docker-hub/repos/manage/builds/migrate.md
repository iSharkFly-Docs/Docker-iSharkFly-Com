---
title: 从自动构建迁移
description: 从自动构建迁移到 CI/CD 工作流
---

# 从自动构建迁移

> [!WARNING]
> Docker Hub 自动化构建是一个已弃用的功能。
> 它将在 2027 年 4 月 1 日完全退役。

本指南说明如何将 Docker Hub 自动构建设置迁移到持续集成（CI）工作流，重点关注 GitHub Actions 和 Bitbucket Pipelines，因为这些是通过自动构建支持的两个版本控制服务的内置 CI 服务。

## 步骤 1：创建访问令牌

要授予 CI 工作流从 Docker Hub 拉取和推送镜像的能力，您首先需要创建访问令牌：

- 对于个人仓库：创建一个具有 **Read & Write** 权限的[个人访问令牌](/security/access-tokens/personal-access-tokens)。

- 对于组织仓库：创建一个具有以下权限的[组织访问令牌](/security/access-tokens/organization-access-tokens)：
  - **Read public repositories**
  - 构建需要从中拉取的任何私有仓库的 **Image Pull**
  - 构建的镜像将被推送到的仓库的 **Image Push**

相同的令牌可用于帐户命名空间下的所有 CI 工作流，前提是它对所有相关的 Docker Hub 仓库具有足够的权限。

将令牌安全地存储在密码管理器或 CI/CD 平台的密钥管理器中。切勿将令牌提交到源代码仓库。

## 步骤 2：提取自动构建配置

对于当前配置为使用自动构建的每个 Docker Hub 仓库，您需要提取其配置以设置 CI 工作流以复制现有功能。提取配置的唯一方法是通过 Docker Hub Web 界面。

1. 登录 [Docker Hub](https://hub.docker.com)。

2. 通过转到 **My Hub** > ***您的命名空间*** > **Repositories** > ***您的仓库*** 导航到您的仓库。

3. 转到 **Builds** 选项卡并选择 **Configure automated builds**。

   如果没有现有的构建配置，则此仓库未配置为自动构建。

4. 记下以下配置详细信息：

   - **Source Repository**：GitHub 或 Bitbucket 仓库。组织是命名空间，仓库是仓库名称。这是您需要添加工作流的位置。

   - **Autotest**：如果为拉取请求启用了自动测试（仅内部或内部和外部），则工作流中需要额外的步骤来运行自动测试步骤。

   - **Repository Links**：不受支持，可以忽略。如果需要链式构建，请参阅 CI 服务的文档，了解如何将构建链接在一起。

   - **Build Rules**：指定构建的触发器、标签和路径。忽略 **Autobuild** 关闭的任何条目。

   - **Build Environment Variables**：作为环境变量注入到构建中的用户定义变量。您需要将这些添加到工作流中。如果环境变量包含密钥，请将它们添加到 CI 服务的密钥管理器中。然后更新您的 Dockerfile 或构建脚本以使用 CI 平台的语法引用这些密钥。有关如何处理密钥，请参阅 CI 服务文档。

### 示例配置

下图显示了一个示例自动构建配置。

![示例自动构建配置](/assets/docker-hub/repos/manage/builds/images/autobuild-example.png)

根据图示示例，您将为此自动构建配置记下以下项目：

- 源代码仓库：GitHub 仓库 `docker/docker-rust-hello`
- 自动测试：已禁用
- 构建规则 1：当检测到对 `main` 分支的新提交时，使用标签 `latest` 构建并推送镜像。Dockerfile 位于 `./Dockerfile`，构建上下文是克隆代码的根目录。
- 构建规则 2：当检测到对匹配正则表达式 `^v([0-9.]+)$` 的标签的新提交时，使用标签 `v{\1}` 构建并推送镜像。Dockerfile 位于 `./Dockerfile`，构建上下文是克隆代码的根目录。
- 环境变量：键 `ENV_KEY`，值 `ENV_VALUE`

## 步骤 3：迁移到 CI/CD 平台

选择与您的源代码仓库托管平台匹配的选项卡。

<Tabs :tabs="[{label:'GitHub Actions',value:'GitHub Actions'},{label:'Bitbucket Pipelines',value:'Bitbucket Pipelines'}]">

<TabItem value="GitHub Actions">

如果您的源代码仓库托管在 GitHub 上，请参阅 [Docker 自动构建示例仓库](https://github.com/docker/autobuilds-actions)。

除 `.github/workflows` 目录下的文件外，所有文件仅用于示例目的。

仓库的自述文件详细说明了如何使用提供的两个工作流之一从自动构建迁移到 GitHub Actions：

- `simple-build` 工作流构建并推送 Docker 镜像到您的 Docker Hub 仓库。
- `full-autobuilds` 工作流包含自动构建运行中常用的所有步骤，包括构建、标记、运行 Docker Compose 测试和运行可选的 bash 钩子文件。

### 迁移步骤

1. 按照[示例仓库自述文件](https://github.com/docker/autobuilds-actions)中的说明在 GitHub 仓库中配置 CI GitHub Action 工作流。

2. 工作流包含关于每个步骤的作用以及应进行更改的位置的注释。需要进行的重要更改包括：

   - 将 `DOCKER_REPOSITORY_NAME` 环境变量设置为 Docker Hub 仓库的全名
   - 设置镜像标记策略
   - 设置工作流触发器

   自述文件和工作流注释中提供了相关文档的链接。

3. 完成迁移到 GitHub Actions 后，从 Docker Hub 仓库中删除构建配置：

   1. 导航到仓库的 **Builds** 选项卡。

   2. 选择 **Configure automated builds**。

   3. 选择 **Delete Build Configuration**。

</TabItem>

<TabItem value="Bitbucket Pipelines">

如果您的源代码仓库托管在 Bitbucket 上，请参阅 [Docker 自动构建 Bitbucket 示例仓库](https://bitbucket.org/docker-io/autobuilds-pipeline)。

除 `bitbucket-pipelines.yml` 文件外，所有文件仅用于示例目的。

仓库的自述文件详细说明了如何使用提供的示例 `bitbucket-pipelines.yml` 配置文件从自动构建迁移到 Bitbucket Pipelines。

管道示例包含三个独立的管道：

- `branches/main`：显示如何在对特定分支的更改时构建、测试和推送镜像
- `tags/*`：显示如何在标签推送时构建、测试和推送镜像，包括使用与 Git 标签相同的标记镜像
- `pull-requests/*`：显示如何从拉取请求构建和测试，但不推送镜像

### 迁移步骤

1. 按照[示例仓库自述文件](https://bitbucket.org/docker-io/autobuilds-pipeline)中的说明在 Bitbucket 仓库中配置 Bitbucket Pipeline。

2. 管道配置中的注释说明了每个部分的作用以及需要进行更改的位置。需要进行的重要更改包括：

   - 将 `DOCKER_REPOSITORY_NAME` 环境变量设置为 Docker Hub 仓库的全名
   - 设置镜像标记策略（请参阅每个管道中设置 `DOCKER_TAG` 变量的位置）
   - 设置分支、标签和/或拉取请求的管道触发器

   自述文件和工作流注释中提供了相关文档的链接。

3. 完成迁移到 Bitbucket Pipelines 后，从 Docker Hub 仓库中删除构建配置：

   1. 导航到仓库的 **Builds** 选项卡。

   2. 选择 **Configure automated builds**。

   3. 选择 **Delete Build Configuration**。

</TabItem>

</Tabs>
