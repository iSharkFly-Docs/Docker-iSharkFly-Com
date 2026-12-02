---
title: 将 Docker Scout 与容器注册表集成
description: 使用 docker scout watch CLI 命令将 Docker Scout 与任何容器注册表集成
---

# 将 Docker Scout 与容器注册表集成

[`docker scout watch`](/reference/cli/docker/scout/watch) 是一个长时间运行的 CLI 进程，它从容器注册表索引镜像并将结果推送到 Docker Scout。它适用于任何 Docker/OCI 兼容的注册表，包括 Amazon ECR、Azure Container Registry、JFrog Artifactory、Harbor 和 Sonatype Nexus。

## 工作原理

您在您控制的主机上运行 `docker scout watch`。该进程可以：

- 监视特定存储库或整个注册表
- 可选地使用 `--all-images` 一次性摄取所有现有镜像
- 使用 `--refresh-registry` 定期刷新存储库列表
- 从支持 Webhook 的注册表接收 Webhook 回调，以实现近实时分析而不是轮询

集成后，Docker Scout 会自动拉取并分析您推送到注册表的镜像。有关镜像的元数据存储在 Docker Scout 平台上，但 Docker Scout 不存储容器镜像本身。有关 Docker Scout 如何处理镜像数据的更多信息，请参阅[数据处理](/scout/deep-dive/data-handling)。

## 设置 `docker scout watch`

1. 选择一个主机来运行 `docker scout watch`。

   主机必须能够通过网络访问您的注册表，并能够通过互联网访问 Scout API (`https://api.scout.docker.com`)。如果您使用 Webhook 回调，注册表还必须能够在配置的端口上访问 `docker scout watch` 主机。

2. 确保您正在运行最新版本的 Scout。

   ```console
   $ docker scout version
   ```

   如有必要，[安装最新版本的 Scout](/scout/install)。

3. 对您的注册表进行 Docker 身份验证。

   ```console
   $ docker login <registry-hostname> --username <user> --password <password-or-access-token>
   ```

   对于 Amazon ECR，请改用 AWS CLI 进行身份验证：

   ```console
   $ aws ecr get-login-password --region <region> | \
     docker login --username AWS --password-stdin \
     <aws_account_id>.dkr.ecr.<region>.amazonaws.com
   ```

   使用的 AWS 身份必须在目标注册表上至少具有 `ecr:GetAuthorizationToken` 和 `ecr:BatchGetImage` 权限。

   对于 Azure Container Registry：

   ```console
   $ docker login <registry-name>.azurecr.io \
     --username <username> \
     --password <password-or-access-token>
   ```

   > [!TIP]
   >
   > 作为最佳实践，请使用具有对注册表只读访问权限的专用用户或令牌。

4. 设置您的 Scout 凭据。

   1. 生成组织访问令牌。有关更多详细信息，请参阅[创建组织访问令牌](/security/access-tokens/organization-access-tokens#create-an-organization-access-token)。
   2. 使用组织访问令牌登录 Docker。

      ```console
      $ docker login --username <your_organization_name>
      ```

      当提示输入密码时，粘贴组织访问令牌。

   3. 将您的本地 Docker 环境连接到您组织的 Docker Scout 服务。

      ```console
      $ docker scout enroll <your_organization_name>
      ```

5. 索引现有镜像。您只需要执行一次此操作。

   ```console
   $ docker scout watch --registry <registry-hostname> --all-images
   ```

6. 通过在 [Scout 控制台](https://scout.docker.com/)上查看镜像来确认镜像已被索引。

7. 持续监视新镜像。

   ```console
   $ docker scout watch --registry <registry-hostname> --refresh-registry
   ```

   `docker scout watch` 是一个长时间运行的进程。将其作为系统服务运行，例如使用 `systemd` 或 `nohup`，以确保它继续在后台运行。使用 `--interval`（默认 60 秒）控制轮询频率，使用 `--repository` 和 `--tag` 缩小范围。

参考：[`docker scout watch`](/reference/cli/docker/scout/watch)

## 特定于注册表的选项

一些注册表除了主机名之外还需要额外的配置，通过 `--registry` 标志作为 `key=value` 字符串传递，例如用于 Webhook 回调的 REST API 端点，或非标准存储库布局。为 `type=artifactory`、`type=harbor` 和 `type=nexus` 提供了内置适配器，`type=oci` 适配器涵盖实现 `_catalog` 端点的任何 OCI 兼容注册表。有关每种类型的完整选项参考，请参阅 [`docker scout watch`](/reference/cli/docker/scout/watch)。

以下示例详细介绍了 `type=artifactory` 适配器。有关等效的 Harbor、Nexus 和通用 OCI 示例，请参阅 CLI 参考。

### 示例：JFrog Artifactory

这些 `type=artifactory` 选项覆盖 `--registry` 选项的通用注册表处理：

| 键              | 是否必需 | 说明                                                                            |
|------------------|:--------:|----------------------------------------------------------------------------------------|
| `type`           |   是    | 必须为 `artifactory`。                                                                 |
| `registry`       |   是    | Docker/OCI 注册表主机名（例如，`example.jfrog.io`）。                               |
| `api`            |   是    | Artifactory REST API 基础 URL（例如，`https://example.jfrog.io/artifactory`）。          |
| `repository`     |   是    | 要监视的存储库（替换 `--repository`）。                                         |
| `includes`       |    否    | 要包含的全局模式（例如，`*/frontend*`）。                                                |
| `excludes`       |    否    | 要排除的全局模式（例如，`*/legacy/*`）。                                                 |
| `port`           |    否    | 要监听 Webhook 回调的本地端口。                                         |
| `subdomain-mode` |    否    | `true` 或 `false`；匹配 Artifactory 的 Docker 布局（子域与存储库路径）。 |

设置 Scout 客户端的凭据以向 Artifactory 进行身份验证，以及 Artifactory 验证其 Webhook 回调的密钥：

```console
$ export DOCKER_SCOUT_ARTIFACTORY_API_USER=<user>
$ export DOCKER_SCOUT_ARTIFACTORY_API_PASSWORD=<password-or-access-token>
$ export DOCKER_SCOUT_ARTIFACTORY_WEBHOOK_SECRET=<random-64-128-character-secret>
```

> [!TIP]
>
> 作为最佳实践，创建一个具有只读访问权限的专用用户，并使用访问令牌而不是密码。将 Webhook 密钥生成为 64-128 个字符的高熵随机字符串。

使用特定于 Artifactory 的注册表字符串索引现有镜像：

```console
$ docker scout watch --registry \
  "type=artifactory,registry=example.jfrog.io,api=https://example.jfrog.io/artifactory,include=*/frontend*,exclude=*/dta/*,repository=docker-local,port=9000,subdomain-mode=true" \
  --all-images
```

然后配置 Artifactory 调用 Webhook：在您的 Artifactory UI 或通过 REST API，为镜像推送/更新事件设置 Webhook，指向您的 `docker scout watch` 主机和端口，并包含 `DOCKER_SCOUT_ARTIFACTORY_WEBHOOK_SECRET` 进行身份验证。有关更多信息，请参阅 [JFrog Artifactory Webhooks 文档](https://jfrog.com/help/r/jfrog-platform-administration-documentation/webhooks)或 [JFrog Artifactory REST API Webhooks 文档](https://jfrog.com/help/r/jfrog-rest-apis/webhooks)。

最后，使用 `--refresh-registry` 而不是 `--all-images` 运行相同的命令作为长时间运行的监视进程，以便将来获取新镜像：

```console
$ docker scout watch --registry \
  "type=artifactory,registry=example.jfrog.io,api=https://example.jfrog.io/artifactory,include=*/frontend*,exclude=*/dta/*,repository=docker-local,port=9000,subdomain-mode=true" \
  --refresh-registry
```
