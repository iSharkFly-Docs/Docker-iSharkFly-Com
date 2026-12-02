---
title: 使用 Docker 加固镜像 chart
description: 了解如何使用 Docker 加固镜像 chart。
---

# 使用 Docker 加固镜像 chart

Docker 加固镜像 (DHI) chart 是由 Docker 提供的从上游源构建的 Helm chart,专为与 Docker 加固镜像兼容而设计。这些 chart 可在 [Docker Hub 上的 DHI 目录](https://hub.docker.com/hardened-images/catalog?types=helmChart)中获得。

DHI chart 包含多层供应链安全功能,这些功能在上游 chart 中不存在:

- SLSA 3 级合规性: 每个 chart 都按照 SLSA Build Level 3 标准构建,包括详细的构建来源证明
- 软件物料清单 (SBOM): 全面的 SBOM 详细列出了 chart 中引用的所有组件
- 加密签名: 所有相关元数据都由 Docker 加密签名以确保完整性和真实性
- 加固配置: Chart 自动引用 Docker 加固镜像以进行安全部署
- 测试兼容性: Chart 经过全面测试,可与 Docker 加固镜像开箱即用

您可以像使用存储在 OCI 注册表中的任何其他 Helm chart 一样使用 DHI chart。
当您拥有 Docker 加固镜像订阅时,您还可以自定义 DHI chart 以引用自定义镜像和镜像仓库。自定义 chart 构建管道确保您的自定义是安全构建的,使用最新的基础 chart,并包含证明。

## 将 Helm chart 和/或其镜像镜像到第三方注册表

如果您想镜像到自己的第三方注册表,可以按照 [镜像 Docker 加固镜像仓库](/dhi/how-to/mirror)中的说明进行 chart、镜像或两者的镜像。

用于镜像容器镜像的相同 `regctl` 工具也可用于镜像 Helm chart,因为 Helm chart 是 OCI 工件。

例如:

```console
regctl image copy \
    "${SRC_CHART_REPO}:${TAG}" \
    "${DEST_REG}/${DEST_CHART_REPO}:${TAG}" \
    --referrers \
    --referrers-src "${SRC_ATT_REPO}" \
    --referrers-tgt "${DEST_REG}/${DEST_CHART_REPO}" \
    --force-recursive
```

## 创建用于拉取镜像的 Kubernetes 密钥

您需要创建一个 Kubernetes 密钥以从 `dhi.io`、Docker Hub 或您自己的注册表拉取镜像。这是必要的,因为 Docker 加固镜像仓库需要身份验证。如果您将镜像镜像到自己的注册表,并且该注册表需要身份验证,您仍然需要创建此密钥。

1. 对于 `dhi.io` 或 Docker Hub,使用您的 Docker 帐户创建一个[个人访问令牌 (PAT)](/security/access-tokens/personal-access-tokens)或[组织访问令牌 (OAT)](/security/access-tokens/organization-access-tokens)。
   确保令牌至少对 Docker 加固镜像仓库具有只读访问权限。
2. 使用以下命令在 Kubernetes 中创建密钥。将 `<your-secret-name>`、`<your-username>`、`<your-personal-access-token>` 和 `<your-email>` 替换为您自己的值。

   > [!NOTE]
   >
   > 您需要在使用 DHI 的每个 Kubernetes 命名空间中创建此密钥。如果您已将 DHI 镜像到另一个注册表,请将 `dhi.io` 替换为您的注册表主机名。将 `<your-username>`、`<your-access-token>` 和 `<your-email>` 替换为您自己的值。如果使用 PAT,`<your-username>` 是 Docker ID;如果使用 OAT,则是您的组织名称。`<your-secret-name>` 是您为密钥选择的名称。

   ```console
   $ kubectl create secret docker-registry <your-secret-name> \
       --docker-server=dhi.io \
       --docker-username=<your-username> \
       --docker-password=<your-access-token> \
       --docker-email=<your-email>
   ```

   例如:

    ```console
    $ kubectl create secret docker-registry dhi-pull-secret \
        --docker-server=dhi.io \
        --docker-username=docs \
        --docker-password=dckr_pat_12345 \
        --docker-email=moby@example.com
   ```

## 安装 Helm chart

要从 Docker 加固镜像安装 Helm chart:

1. 使用 Helm 登录到注册表:

   ```console
   $ echo $ACCESS_TOKEN | helm registry login dhi.io --username <your-username> --password-stdin
   ```

    将 `<your-username>` 替换并设置 `$ACCESS_TOKEN`。

2. 使用 `helm install` 安装 chart。可选地,您还可以使用 `--dry-run` 标志来测试安装,而不实际安装任何内容。


   ```console
   $ helm install <release-name> oci://dhi.io/<helm-chart-repository> --version <chart-version> \
     --set "imagePullSecrets[0].name=<your-secret-name>"
   ```

   相应地替换 `<helm-chart-repository>` 和 `<chart-version>`。如果 chart 在您自己的注册表或另一个仓库中,请将 `dhi.io/<helm-chart-repository>` 替换为您自己的位置。将 `<your-secret-name>` 替换为从[创建用于拉取镜像的 Kubernetes 密钥](#create-a-kubernetes-secret-for-pulling-images)创建的镜像拉取密钥的名称。

## 自定义 Helm chart

您可以自定义 Docker 加固镜像 Helm chart 以引用自定义镜像和镜像仓库。有关更多详细信息,请参阅[自定义 Docker 加固镜像和 chart](/dhi/how-to/customize)。

## 验证 Helm chart 并查看其证明

您可以验证 Helm chart。有关更多详细信息,请参阅[使用 Docker Scout 验证 Helm chart 证明](/dhi/how-to/verify#verify-helm-chart-attestations-with-docker-scout)。
