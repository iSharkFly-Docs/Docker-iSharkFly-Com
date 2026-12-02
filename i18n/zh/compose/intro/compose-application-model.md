---
title: Compose 工作原理
description: 了解 Docker Compose 的工作原理，从应用模型到 Compose 文件和 CLI，并跟随一个详细示例。
---

# Compose 工作原理

使用 Docker Compose，你可以使用 YAML 配置文件（称为 [Compose 文件](#the-compose-file)）来配置应用程序的服务，然后使用 [Compose CLI](#cli) 从配置中创建和启动所有服务。

Compose 文件（或 `compose.yaml` 文件）遵循 [Compose 规范](/reference/compose-file/) 提供的规则，定义多容器应用程序。这是正式 [Compose 规范](https://github.com/compose-spec/compose-spec) 的 Docker Compose 实现。

<details class="details custom-block">
<summary>Compose 应用模型</summary>

应用程序的计算组件被定义为[服务](/reference/compose-file/services)。服务是一个抽象概念，在平台上通过运行相同的容器镜像和配置一次或多次来实现。

服务通过[网络](/reference/compose-file/networks)相互通信。在 Compose 规范中，网络是一种平台能力抽象，用于在连接在一起的服务内的容器之间建立 IP 路由。

服务将持久数据存储和共享到[卷](/reference/compose-file/volumes)中。规范将这种持久数据描述为具有全局选项的高级文件系统挂载。

某些服务需要依赖于运行时或平台的配置数据。为此，规范定义了一个专用的[配置](/reference/compose-file/configs)概念。从容器内部来看，配置的行为类似于卷——它们作为文件挂载。但是，配置在平台级别的定义方式不同。

[密钥](/reference/compose-file/secrets)是针对敏感数据的特定配置数据类型，不应在没有安全考虑的情况下暴露。密钥作为挂载到容器中的文件提供给服务，但提供敏感数据的平台特定资源足够特殊，值得在 Compose 规范中拥有独特的概念和定义。

> [!NOTE]
>
> 对于卷、配置和密钥，你可以在顶层进行简单声明，然后在服务级别添加更多平台特定信息。

运行到完成的一次性工作（而不是像服务那样保持运行）被定义为[作业](/reference/compose-file/jobs)。规范为数据库迁移和备份等工作负载定义了专用的作业概念，这些工作负载按需运行或按 cron 计划运行。Docker Engine 记录每次运行的状态和退出代码，因此结果在容器移除后仍然存在。作业是实验性功能。计划作业需要在 Docker Engine 中开启[作业扩展](/engine/daemon/jobs#turn-on-the-jobs-extension)。

项目是应用程序规范在平台上的单个部署。项目名称通过顶层 [`name`](/reference/compose-file/version-and-name) 属性设置，用于将资源组合在一起，并将它们与其他应用程序或具有不同参数的同一 Compose 指定应用程序的其他安装隔离开来。如果你在平台上创建资源，必须在资源名称前加上项目前缀，并设置标签 `com.docker.compose.project`。

Compose 提供了一种为你设置自定义项目名称并覆盖此名称的方法，以便可以在同一基础设施上部署两次相同的 `compose.yaml` 文件，无需更改，只需传递不同的名称即可。

</details> 

## Compose 文件

Compose 文件的默认路径是放置在工作目录中的 `compose.yaml`（首选）或 `compose.yml`。
为了向后兼容早期版本，Compose 还支持 `docker-compose.yaml` 和 `docker-compose.yml`。
如果两个文件都存在，Compose 优先使用规范的 `compose.yaml`。

你可以使用[片段](/reference/compose-file/fragments)和[扩展](/reference/compose-file/extension)来保持 Compose 文件高效且易于维护。

多个 Compose 文件可以[合并](/reference/compose-file/merge)在一起来定义应用模型。YAML 文件的组合是通过根据你设置的 Compose 文件顺序追加或覆盖 YAML 元素来实现的。
简单的属性和映射会被最高顺序的 Compose 文件覆盖，列表则通过追加进行合并。相对路径基于第一个 Compose 文件的父文件夹解析，无论合并的补充文件是否托管在其他文件夹中。由于某些 Compose 文件元素既可以表示为单个字符串，也可以表示为复杂对象，因此合并应用于扩展形式。有关更多信息，请参阅[使用多个 Compose 文件](/compose/how-tos/multiple-compose-files/)。

如果你想重用其他 Compose 文件，或将应用模型的部分分解为单独的 Compose 文件，也可以使用 [`include`](/reference/compose-file/include)。如果你的 Compose 应用程序依赖于由不同团队管理的另一个应用程序，或需要与其他人共享，这将非常有用。

## CLI

Docker CLI 允许你通过 `docker compose` 命令及其子命令与 Docker Compose 应用程序进行交互。如果你使用的是 Docker Desktop，默认情况下会包含 Docker Compose CLI。

使用 CLI，你可以管理在 `compose.yaml` 文件中定义的多容器应用程序的生命周期。CLI 命令使你能够轻松启动、停止和配置应用程序。

### 关键命令 

启动 `compose.yaml` 文件中定义的所有服务：

```console
$ docker compose up
```

停止并删除正在运行的服务：

```console
$ docker compose down 
```

如果你想监控正在运行的容器的输出并调试问题，可以使用以下命令查看日志： 

```console
$ docker compose logs
```

列出所有服务及其当前状态：

```console
$ docker compose ps
```

有关所有 Compose CLI 命令的完整列表，请参阅[参考文档](/reference/cli/docker/compose/)。

## 示例说明

以下示例说明了上述 Compose 概念。该示例是非规范性的。

考虑一个分为前端 Web 应用程序和后端服务的应用程序。

前端在运行时使用由基础设施管理的 HTTP 配置文件进行配置，提供外部域名，以及由平台安全密钥存储注入的 HTTPS 服务器证书。

后端将数据存储在持久卷中。

两个服务在隔离的后端网络上相互通信，而前端还连接到前端网络，并公开端口 443 供外部使用。

![Compose 应用示例](/assets/compose/images/compose-application.webp)

示例应用程序由以下部分组成：

- 两个服务，由 Docker 镜像支持：`webapp` 和 `database`
- 一个密钥（HTTPS 证书），注入到前端
- 一个配置（HTTP），注入到前端
- 一个持久卷，附加到后端
- 两个网络

```yml
services:
  frontend:
    image: example/webapp
    ports:
      - "443:8043"
    networks:
      - front-tier
      - back-tier
    configs:
      - httpd-config
    secrets:
      - server-certificate

  backend:
    image: example/database
    volumes:
      - db-data:/etc/data
    networks:
      - back-tier

volumes:
  db-data:

configs:
  httpd-config:
    external: true

secrets:
  server-certificate:
    external: true

networks:
  # The presence of these objects is sufficient to define them
  front-tier: {}
  back-tier: {}
```

`docker compose up` 命令启动 `frontend` 和 `backend` 服务，创建必要的网络和卷，并将配置和密钥注入到前端服务中。

`docker compose ps` 提供服务当前状态的快照，使你可以轻松查看哪些容器正在运行、它们的状态以及它们正在使用的端口：

```text
$ docker compose ps

NAME                IMAGE                COMMAND                  SERVICE             CREATED             STATUS              PORTS
example-frontend-1  example/webapp       "nginx -g 'daemon of…"   frontend            2 minutes ago       Up 2 minutes        0.0.0.0:443->8043/tcp
example-backend-1   example/database     "docker-entrypoint.s…"   backend             2 minutes ago       Up 2 minutes
```

## 下一步 

- [尝试快速入门指南](/compose/gettingstarted)
- [探索一些示例应用](https://github.com/docker/awesome-compose)
- [熟悉 Compose 规范](/reference/compose-file/)
