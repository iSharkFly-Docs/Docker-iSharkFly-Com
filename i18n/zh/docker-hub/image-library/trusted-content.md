---
title: 可信内容
description: 了解 Docker Hub 的可信内容。
---

# 可信内容

Docker Hub 的可信内容提供了一系列精选的高质量、安全的镜像，旨在让开发人员对其使用的资源的可靠性和安全性充满信心。这些镜像稳定、定期更新，并遵循行业最佳实践，使它们成为构建和部署应用程序的坚实基础。Docker Hub 的可信内容包括 Docker 官方镜像、Docker 加固镜像和图表、已验证发布者镜像以及 Docker 赞助的开源软件镜像。

## Docker 官方镜像

Docker 官方镜像是托管在 Docker Hub 上的一组精选的 Docker 仓库。

Docker 建议您在项目中使用 Docker 官方镜像。这些镜像具有清晰的文档、推广最佳实践，并定期更新。Docker 官方镜像支持大多数常见用例，使它们非常适合新的 Docker 用户。高级用户可以从更专业的镜像变体中受益，也可以将 Docker 官方镜像作为您的 `Dockerfile` 学习过程的一部分进行审查。

> [!NOTE]
>
> Docker 官方镜像的使用受 [Docker 服务条款](https://www.docker.com/legal/docker-terms-service/) 的约束。

这些镜像提供了作为大多数用户起点的基本仓库。

这些包括操作系统，如 [Ubuntu](https://hub.docker.com/_/ubuntu/) 和 [Alpine](https://hub.docker.com/_/alpine/)，编程语言运行时，如 [Python](https://hub.docker.com/_/python) 和 [Node](https://hub.docker.com/_/node)，以及其他基本工具，如 [memcached](https://hub.docker.com/_/memcached) 和 [MySQL](https://hub.docker.com/_/mysql)。

这些镜像是 Docker Hub 上 [最安全的镜像](https://www.docker.com/blog/enhancing-security-and-transparency-with-docker-official-images/) 之一。这一点尤其重要，因为 Docker 官方镜像是 Docker Hub 上最受欢迎的镜像之一。通常，Docker 官方镜像很少或没有包含 CVE 的软件包。

这些镜像体现了 [Dockerfile 最佳实践](/build/building/best-practices)，并提供清晰的文档作为其他 Dockerfile 作者的参考。

属于此计划的镜像在 Docker Hub 上有一个特殊的徽章，使您更容易识别属于 Docker 官方镜像的项目。

![Docker 官方镜像徽章](/assets/docker-hub/images/official-image-badge-iso.png)

### 支持的标签和相应的 Dockerfile 链接

每个 Docker 官方镜像的仓库描述包含一个**支持的标签和相应的 Dockerfile 链接**部分，该部分列出了所有当前标签以及创建带有这些标签的镜像的 Dockerfile 链接。本节的目的是显示可用的镜像变体。

![示例：Ubuntu 的支持标签](/assets/docker-hub/images/supported_tags.webp)

同一行上列出的标签都指向同一基础镜像。多个标签可以指向同一镜像。例如，在从 `ubuntu` Docker 官方镜像仓库截取的前面的屏幕截图中，标签 `24.04`、`noble-20240225`、`noble` 和 `devel` 都指向同一镜像。

Docker 官方镜像的 `latest` 标签通常针对易用性进行了优化，并包含各种有用的软件，例如开发人员和构建工具。通过将镜像标记为 `latest`，镜像维护者实质上建议将该镜像用作默认镜像。换句话说，如果您不知道要使用哪个标签或不熟悉底层软件，您应该从 `latest` 镜像开始。随着您对软件和镜像变体的理解加深，您可能会发现其他镜像变体更适合您的需求。

### Slim 镜像

许多语言堆栈，如 [Node.js](https://hub.docker.com/_/node/)、[Python](https://hub.docker.com/_/python/) 和 [Ruby](https://hub.docker.com/_/ruby/)，都有 `slim` 标签变体，旨在提供轻量级、生产就绪的基础镜像，软件包更少。

`slim` 镜像的典型使用模式是作为[多阶段构建](/build/building/multi-stage)最终阶段的基础镜像。例如，您在构建的第一阶段使用 `latest` 变体构建应用程序，然后将应用程序复制到基于 `slim` 变体的最终阶段中。这是一个示例 `Dockerfile`。

```dockerfile
FROM node:latest AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . ./
FROM node:slim
WORKDIR /app
COPY --from=build /app /app
CMD ["node", "app.js"]
```

### Alpine 镜像

许多 Docker 官方镜像仓库还提供 `alpine` 变体。这些镜像构建在 [Alpine Linux](https://www.alpinelinux.org/) 发行版之上，而不是 Debian 或 Ubuntu。Alpine Linux 专注于为容器镜像提供小型、简单和安全的基础，Docker 官方镜像 `alpine` 变体通常旨在仅安装必要的软件包。因此，Docker 官方镜像 `alpine` 变体通常比 `slim` 变体更小。

需要注意的主要警告是 Alpine Linux 使用 [musl libc](https://musl.libc.org/) 而不是 [glibc](https://www.gnu.org/software/libc/)。此外，为了最小化镜像大小，基于 Alpine 的镜像默认情况下不包含 Git 或 Bash 等工具是不常见的。根据程序中 libc 要求或假设的深度，您可能会因缺少库或工具而遇到问题。

当您使用 Alpine 镜像作为基础时，请考虑以下选项，以使您的程序与 Alpine Linux 和 musl 兼容：

- 针对 musl libc 编译您的程序
- 将 glibc 库静态链接到您的程序中
- 完全避免 C 依赖项（例如，在没有 CGO 的情况下构建 Go 程序）
- 在您的 Dockerfile 中自己添加所需的软件。

如果您不熟悉，请参阅 Docker Hub 上的 `alpine` 镜像[描述](https://hub.docker.com/_/alpine)，了解如何安装软件包的示例。

### 代号

带有看起来像玩具总动员角色的单词（例如 `bookworm`、`bullseye` 和 `trixie`）或形容词（例如 `jammy` 和 `noble`）的标签表示它们用作基础镜像的 Linux 发行版的代号。Debian 发行版代号[基于玩具总动员角色](https://en.wikipedia.org/wiki/Debian_version_history#Naming_convention)，而 Ubuntu 的代号采用"形容词 + 动物"的形式。例如，Ubuntu 24.04 的代号是"Noble Numbat"。

Linux 发行版指示符很有用，因为许多 Docker 官方镜像提供基于多个底层发行版版本构建的变体（例如 `postgres:bookworm` 和 `postgres:trixie`）。

### 其他标签

除了此处描述的标签外，Docker 官方镜像标签还可能包含其他提示，说明其镜像变体的用途。这些标签变体通常在 Docker 官方镜像仓库文档中进行解释。阅读"如何使用此镜像"和"镜像变体"部分将帮助您了解如何使用这些变体。

### 拉取失败故障排除

如果您在拉取 Docker 官方镜像时遇到失败，请检查 `DOCKER_CONTENT_TRUST` 环境变量是否设置为 `1`。Docker 内容信任正在退役，该服务对于拉取不再可靠。要解决拉取失败，请取消设置 `DOCKER_CONTENT_TRUST`。有关更多信息，请参阅 [Docker 内容信任 (DCT)](/retired#docker-content-trust-dct)。

## Docker 加固镜像

Docker 加固镜像 (DHI) 是由 Docker 维护的最小、安全且生产就绪的容器基础和应用程序镜像。DHI 还包括从上游源构建并作为 OCI 工件在 Docker Hub 中发布的 Docker 提供的加固 Helm 图表。

DHI 旨在减少漏洞并简化合规性，同时适应现有的 Docker 工作流程，几乎不需要或不需要重新工具。Docker 在 DHI 镜像中保持接近零的 CVE，DHI 镜像和图表包括签名的安全元数据，例如 SBOM 和来源证明。

镜像和图表仓库在 Docker Hub 上有特殊的徽章，使识别可信的 DHI 内容更加容易。

![Docker 加固镜像徽章](/assets/docker-hub/images/dhi-image-label.png)

![Docker 加固图表徽章](/assets/docker-hub/images/dhi-chart-label.png)

要浏览可用的仓库，请参阅 [Docker 加固镜像目录](https://hub.docker.com/hardened-images/catalog)。有关实施指南，请参阅 [Docker 加固镜像](/dhi/)。

## 已验证发布者镜像

Docker 已验证发布者计划提供来自 Docker 验证的商业发布者的高质量镜像。

这些镜像帮助开发团队构建安全的软件供应链，最大限度地减少在流程早期暴露于恶意内容的风险，从而节省时间和金钱。

属于此计划的镜像在 Docker Hub 上有一个特殊的徽章，使用户更容易识别 Docker 已验证为高质量商业发布者的项目。

![Docker 已验证发布者徽章](/assets/docker-hub/images/verified-publisher-badge-iso.png)

## Docker 赞助的开源软件镜像

Docker 赞助的开源软件 (OSS) 计划提供由 Docker 赞助的开源项目发布和维护的镜像。

属于此计划的镜像在 Docker Hub 上有一个特殊的徽章，使用户更容易识别 Docker 已验证为可信、安全和活跃的开源项目。

![Docker 赞助的开源徽章](/assets/docker-hub/images/sponsored-badge-iso.png)
