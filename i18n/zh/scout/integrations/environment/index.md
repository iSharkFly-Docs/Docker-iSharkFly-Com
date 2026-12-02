---
title: 将 Docker Scout 与环境集成
description: Docker Scout 可以与运行时环境集成，为您提供有关软件供应链的实时洞察。
---

# 将 Docker Scout 与环境集成

您可以将 Docker Scout 与您的运行时环境集成，并获取有关正在运行的工作负载的洞察。这为您提供了已部署工件的安全状态的实时视图。

Docker Scout 允许您定义多个环境，并将镜像分配到不同的环境。这为您提供了软件供应链的完整概览，并让您查看和比较环境之间的差异，例如预发布和生产环境。

如何定义和命名环境由您决定。您可以使用对您有意义且符合应用程序交付方式的模式。

## 分配到环境

每个环境都包含对多个镜像的引用。这些引用代表当前在该特定环境中运行的容器。

例如，假设您在生产环境中运行 `myorg/webapp:3.1`，您可以将该标签分配到您的 `production` 环境。您可能在预发布环境中运行同一镜像的不同版本，在这种情况下，您可以将该版本的镜像分配到 `staging` 环境。

要将环境添加到 Docker Scout，您可以：

- 使用 `docker scout env <environment> <image>` CLI 命令手动将镜像记录到环境
- 启用运行时集成以自动检测环境中的镜像。

Docker Scout 支持以下运行时集成：

- [Docker Scout GitHub Action](https://github.com/marketplace/actions/docker-scout#record-an-image-deployed-to-an-environment)
- [CLI 客户端](/scout/integrations/environment/cli)

> [!NOTE]
>
> 只有组织所有者可以创建新环境并设置集成。
> 此外，Docker Scout 只会在镜像[已被分析](/scout/explore/analysis)的情况下才会将镜像分配到环境，无论是手动分析还是通过[注册表集成](/scout/integrations/#container-registries)分析。

## 列出环境

要查看组织的所有可用环境，您可以使用 `docker scout env` 命令。

```console
$ docker scout env
```

默认情况下，这会打印您个人 Docker 组织的所有环境。要列出您所属的另一个组织的环境，请使用 `--org` 标志。

```console
$ docker scout env --org <org>
```

您可以使用 `docker scout config` 命令更改默认组织。这会更改所有 `docker scout` 命令的默认组织，不仅仅是 `env`。

```console
$ docker scout config organization <org>
```

## 环境之间的比较

将镜像分配到环境可让您在环境之间进行比较。这对于 GitHub 拉取请求等场景非常有用，可以将从 PR 中的代码构建的镜像与预发布或生产环境中的相应镜像进行比较。

您还可以使用 [`docker scout compare`](/reference/cli/docker/scout/compare) CLI 命令上的 `--to-env` 标志与流进行比较：

```console
$ docker scout compare --to-env production myorg/webapp:latest
```

## 查看环境的镜像

要查看环境的镜像：

1. 转到 Docker Scout 控制台中的[镜像页面](https://scout.docker.com/)。
2. 打开 **Environments** 下拉菜单。
3. 选择您要查看的环境。

列表显示已分配到所选环境的所有镜像。如果您在环境中部署了同一镜像的多个版本，所有版本的镜像都会显示在列表中。

或者，您可以使用 `docker scout env` 命令从终端查看镜像。

```console
$ docker scout env production
docker/scout-demo-service:main@sha256:ef08dca54c4f371e7ea090914f503982e890ec81d22fd29aa3b012351a44e1bc
```

### 镜像标签不匹配

当您在 **Images** 选项卡上选择了某个环境时，列表中的标签代表用于部署镜像的标签。标签是可变的，这意味着您可以更改标签所引用的镜像摘要。如果 Docker Scout 检测到标签引用的是过时的摘要，镜像名称旁边会显示一个警告图标。
