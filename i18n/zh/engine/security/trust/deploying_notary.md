---
title: 使用 Compose 部署 Notary 服务器
description: 部署 Notary
---

# 使用 Compose 部署 Notary 服务器

部署 Notary 服务器最简单的方法是使用 Docker Compose。要遵循本页上的步骤，您必须已经[安装 Docker Compose](/compose/install/)。

1. 克隆 Notary 仓库。
   
   ```console
   $ git clone https://github.com/theupdateframework/notary.git
   ```

2. 使用示例证书构建并启动 Notary 服务器。

   ```console
   $ docker compose up -d 
   ```

   有关如何部署 Notary 服务器的更详细文档，请参阅[运行 Notary 服务的说明](https://github.com/theupdateframework/notary/blob/master/docs/running_a_service.md)以及 [Notary 仓库](https://github.com/theupdateframework/notary)以获取更多信息。

3. 在尝试与 Notary 服务器交互之前，请确保您的 Docker 或 Notary 客户端信任 Notary 服务器的证书。

请参阅 [Docker](/reference/cli/docker/#notary) 或
[Notary](https://github.com/docker/notary#using-notary) 的说明，具体取决于您使用的是哪一个。

## 如果您想在生产环境中使用 Notary

本页上的 Compose 示例用于本地测试并使用示例证书。对于生产部署，请遵循上游的[运行 Notary 服务的说明](https://github.com/theupdateframework/notary/blob/master/docs/running_a_service.md)和 [Notary 仓库](https://github.com/theupdateframework/notary)的其余部分。
