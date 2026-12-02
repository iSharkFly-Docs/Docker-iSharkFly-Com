---
title: 在生产环境中使用 Compose
description: 了解如何为生产环境配置、部署和更新 Docker Compose 应用程序。
---

# 在生产环境中使用 Compose

当您在开发中使用 Compose 定义应用程序时，可以使用此定义在不同的环境中运行应用程序，例如 CI、预发布和生产环境。

部署应用程序最简单的方法是在单个服务器上运行它，类似于运行开发环境的方式。如果要扩展应用程序，可以在 Swarm 集群上运行 Compose 应用。

### 修改 Compose 文件以用于生产环境

您可能需要对应用配置进行更改以使其为生产环境做好准备。这些更改可能包括：

- 删除应用程序代码的任何卷绑定，以便代码保留在容器内部，不能从外部更改
- 绑定到主机上的不同端口
- 以不同方式设置环境变量，例如减少日志记录的详细程度，或指定外部服务（如电子邮件服务器）的设置
- 指定重启策略，例如 [`restart: always`](/reference/compose-file/services#restart)，以避免停机
- 添加额外的服务，例如日志聚合器

因此，请考虑定义一个额外的 Compose 文件，例如 `compose.production.yaml`，其中包含特定于生产环境的配置细节。此配置文件只需包含您要从原始 Compose 文件进行的更改。然后将额外的 Compose 文件应用于原始 `compose.yaml` 以创建新配置。

一旦有了第二个配置文件，就可以使用 `-f` 选项：

```console
$ docker compose -f compose.yaml -f compose.production.yaml up -d
```

有关更完整的示例和其他选项，请参阅[使用多个 Compose 文件](/compose/how-tos/multiple-compose-files/)。

### 部署更改

当您对应用代码进行更改时，请记住重建镜像并重新创建应用的容器。要重新部署名为 `web` 的服务，请使用：

```console
$ docker compose build web
$ docker compose up --no-deps -d web
```

第一个命令重建 `web` 的镜像，然后停止、销毁并重新创建 `web` 服务。`--no-deps` 标志防止 Compose 也重新创建 `web` 依赖的任何服务。

### 在单个服务器上运行 Compose

您可以通过适当设置 `DOCKER_HOST`、`DOCKER_TLS_VERIFY` 和 `DOCKER_CERT_PATH` 环境变量，使用 Compose 将应用程序部署到远程 Docker 主机。有关更多信息，请参阅[预定义环境变量](/compose/how-tos/environment-variables/envvars)。

一旦设置了环境变量，所有正常的 `docker compose` 命令都可以正常工作，无需进一步配置。

## 下一步

- [熟悉 Compose 的信任模型](/compose/trust-model)
- [使用多个 Compose 文件](/compose/how-tos/multiple-compose-files/)
