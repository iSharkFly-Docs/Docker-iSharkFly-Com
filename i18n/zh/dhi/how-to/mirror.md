---
title: 镜像 Docker 加固镜像仓库
description: 了解如何将镜像复制到您组织的命名空间,以及如何将其推送到其他私有注册表。
---

# 镜像 Docker 加固镜像仓库

> **订阅:** Docker 加固镜像 Select 或 Enterprise

镜像需要 DHI Select 或 Enterprise 订阅。如果没有订阅,您可以直接从 `dhi.io` 拉取 Docker 加固镜像,无需镜像。使用 DHI Select 或 Enterprise 订阅,您必须镜像到您的组织才能获得:

- 合规性变体(支持 FIPS 或符合 STIG 的镜像)
- 扩展生命周期支持 (ELS) 变体(需要附加组件)
- 镜像或 Helm chart 自定义
- 气隙或受限网络环境
- [SLA 支持的安全更新](https://docs.docker.com/go/dhi-sla/)

## 如何镜像

本主题涵盖 Docker 加固镜像 (DHI) 仓库的两种镜像类型:

- [镜像到您的组织](#mirror-a-dhi-repository-to-your-organization):
  将 DHI 仓库镜像到 Docker Hub 上您组织的命名空间。

- [镜像到第三方注册表](#mirror-a-dhi-repository-to-a-third-party-registry): 将
  仓库镜像到其他容器注册表,例如 Amazon ECR、Google Artifact
  Registry 或私有 Harbor 实例。

## 将 DHI 仓库镜像到您的组织

组织所有者、编辑者和具有[自定义角色](/security/roles-and-permissions/custom-roles/)
(包括 DHI 镜像权限)的成员可以创建、查看和管理镜像。
使用 CLI 或 Terraform 时,您还可以使用具有适当权限范围的
[组织访问令牌 (OAT)](/security/access-tokens/organization-access-tokens) 进行镜像,
无需基于角色的访问。

当具有包含 DHI 镜像权限的自定义角色的成员
创建镜像时,Docker 会自动在您的组织中创建和管理
`dhi-mirroring-admins` 团队,将该成员添加到其中,并
授予该团队访问新镜像的权限。这使成员可以管理他们
创建的镜像,而无需组织所有者或编辑者访问权限。由
组织所有者或编辑者创建的镜像不使用此团队。从此
团队中删除成员可能会影响他们查看和管理镜像的能力。

您可以将镜像和 chart 仓库镜像到 Docker Hub 上您组织的命名空间。镜像使仓库在您的组织内可用,并允许您根据您的环境对其进行自定义:

- 镜像仓库: 镜像允许您通过添加包、
  OCI 工件(例如自定义证书或其他工具)、环境
  变量、标签和其他配置设置来自定义镜像。有关更多详细信息,请参阅
  [自定义 Docker 加固镜像](/dhi/how-to/customize#customize-a-docker-hardened-image)。

- Chart 仓库: 镜像允许您自定义 chart 中的镜像引用。
  当使用自定义镜像或当您已将镜像镜像到第三方注册表
  并需要 chart 引用这些自定义位置时,这特别有用。有关更多详细信息,请参阅[自定义 Docker
  加固 Helm chart](/dhi/how-to/customize#customize-a-docker-hardened-helm-chart)。

<Tabs :tabs="[{label:'Docker Hub',value:'Docker Hub'},{label:'CLI',value:'CLI'},{label:'Terraform',value:'Terraform'}]">

<TabItem value="Docker Hub">

1. 转到 [Docker Hub](https://hub.docker.com) 并登录。
2. 选择 **My Hub**。
3. 在命名空间下拉菜单中,选择您的组织。
4. 选择 **Hardened Images** > **Catalog**。
5. 选择一个 DHI 仓库以查看其详细信息。
6. 镜像仓库:
    - 要镜像镜像仓库,请选择 **Use this image** > **Mirror
      repository**,然后按照屏幕上的说明操作。如果您有 ELS 附加组件,还可以
      选择 **Enable support for end-of-life versions**。
    - 要镜像 Helm chart 仓库,请选择 **Use this chart**,然后按照屏幕上的说明操作。

所有标签可能需要几分钟才能完成镜像。

</TabItem>

<TabItem value="CLI">

使用您的 Docker 凭据、具有 **Read & Write** 权限的
[个人访问令牌 (PAT)](/security/access-tokens/personal-access-tokens) 或
[组织访问令牌 (OAT)](/security/access-tokens/organization-access-tokens)
通过 `docker login` 进行身份验证。使用 OAT 时,可用的
操作取决于令牌的权限范围:

- 要列出镜像仓库,OAT 必须对相关仓库具有读取(拉取)访问权限。
  结果的范围限定为 OAT 可以访问的仓库。
- 要创建到现有目标仓库的镜像,OAT 必须对该仓库具有
  推送访问权限。要创建到尚不存在的新目标
  仓库的镜像,OAT 必须具有组织范围的仓库
  访问权限(例如,具有拉取或推送权限的 `<org>/*`)。对
  未来仓库名称的仓库范围访问权限是不够的。
- 要停止镜像,OAT 必须对相关仓库具有推送访问权限。
- 具有公共仓库只读访问权限的 OAT 无法列出或管理镜像
  仓库。

使用 [`docker dhi mirror`](/reference/cli/docker/dhi/mirror/) 命令:

```console
$ docker dhi mirror start --org my-org \
  dhi/golang,my-org/dhi-golang \
  dhi/nginx,my-org/dhi-nginx \
  dhi/prometheus-chart,my-org/dhi-prometheus-chart
```

使用依赖项进行镜像:

```console
$ docker dhi mirror start --org my-org dhi/golang,my-org/dhi-golang --dependencies
```

列出组织中的镜像镜像:

```console
$ docker dhi mirror list --org my-org
```

按名称或类型过滤镜像镜像:

```console
$ docker dhi mirror list --org my-org --filter python
$ docker dhi mirror list --org my-org --type image
$ docker dhi mirror list --org my-org --type helm-chart
```

</TabItem>

<TabItem value="Terraform">

您可以使用 [DHI Terraform
provider](/dhi/tools/terraform) 将 DHI 镜像作为基础设施即代码进行管理。

为要镜像的每个仓库定义 `dhi_mirror` 资源:

```hcl
resource "dhi_mirror" "golang" {
  source_namespace = "dhi"
  source_name      = "golang"
  destination_name = "dhi-golang"
}

resource "dhi_mirror" "nginx" {
  source_namespace = "dhi"
  source_name      = "nginx"
  destination_name = "dhi-nginx"
}
```

要启用扩展生命周期支持 (ELS) 变体,请设置 `els` 属性:

```hcl
resource "dhi_mirror" "golang" {
  source_namespace = "dhi"
  source_name      = "golang"
  destination_name = "dhi-golang"
  els              = true
}
```

运行 `terraform apply` 以创建镜像。

有关资源属性的完整列表,请参阅 [Terraform Registry
文档](https://registry.terraform.io/providers/docker-hardened-images/dhi/latest/docs/resources/mirror)。

</TabItem>

</Tabs>

镜像后,仓库将出现在您组织的仓库列表中,
前缀为 `dhi-`,并继续接收更新的镜像。它的行为就像任何
其他 Docker Hub 仓库一样,因此您可以管理访问和权限、配置
webhook,并使用其他标准 Hub 功能。有关详细信息,请参阅 [Docker Hub
仓库](/docker-hub/repos/)。

### EU 区域中的镜像

如果您组织的 DHI 订阅在 EU 区域,Docker 会在 EU 的 Docker Hub 上创建您的镜像仓库。在您的订阅移至 EU 区域之前创建的镜像保留在其原始区域。有关详细信息,包括如何获取 EU 区域的订阅,请参阅 [EU 数据
驻留](/dhi/explore/eu-region)。

### 停止镜像仓库

停止镜像后,仓库仍然存在,但不再接收
更新。您仍然可以使用最后镜像的镜像或 chart。

> [!NOTE]
>
> 如果您只想停止镜像 ELS 版本,可以在镜像仓库的 **Settings** 选项卡中清除 ELS
> 选项。

<Tabs :tabs="[{label:'Docker Hub',value:'Docker Hub'},{label:'CLI',value:'CLI'},{label:'Terraform',value:'Terraform'}]">

<TabItem value="Docker Hub">

1. 转到 [Docker Hub](https://hub.docker.com) 并登录。
2. 选择 **My Hub**。
3. 在命名空间下拉菜单中,选择可以访问 DHI 的组织。
4. 选择 **Hardened Images** > **Manage**。
5. 选择 **Mirrored Images** 或 **Mirrored Helm charts** 选项卡。
6. 在要停止镜像的仓库的最右列中,选择菜单图标。
7. 选择 **Stop mirroring**。

</TabItem>

<TabItem value="CLI">

使用您的 Docker 凭据、具有 **Read & Write** 权限的
[个人访问令牌 (PAT)](/security/access-tokens/personal-access-tokens) 或
对相关仓库具有推送访问权限的[组织访问令牌
(OAT)](/security/access-tokens/organization-access-tokens)
通过 `docker login` 进行身份验证。

使用 [`docker dhi mirror`](/reference/cli/docker/dhi/mirror/) 命令:

```console
$ docker dhi mirror stop --org my-org dhi-golang
```

</TabItem>

<TabItem value="Terraform">

要停止镜像,请从 Terraform
配置中删除 `dhi_mirror` 资源并运行 `terraform apply`。仓库将保留在您的
组织中,但不再接收更新。

</TabItem>

</Tabs>

## 将 DHI 仓库镜像到第三方注册表

将 DHI 仓库镜像到 Docker Hub 上的您的组织后,您可以
选择将其镜像到其他容器注册表,例如 Amazon ECR、Google
Artifact Registry、GitHub Container Registry 或私有 Harbor 实例。

您可以使用任何标准工作流来镜像镜像,例如
[Docker CLI](/reference/cli/docker/)、[Docker Hub Registry
API](/reference/api/registry/latest/)、第三方注册表工具或 CI/CD
自动化。

镜像镜像需要复制镜像及其关联的签名
证明,包括 SBOM、来源和 VEX。仅复制镜像不会
在目标注册表中保留这些证明。

`dhi.io` 代理提供对 DHI 目录镜像及其关联
证明的访问。它从 Docker Hub 检索镜像清单和层,并
从 `registry.scout.docker.com` 检索证明。

客户镜像和自定义镜像通过 Docker Hub 上您组织的
仓库访问。这些仓库无法通过
`dhi.io` 访问。因此,以下示例使用两个源位置:
`docker.io/<your-org>/<repository>` 用于镜像,
`registry.scout.docker.com/<your-org>/<repository>` 用于其证明。两者都
复制到目标注册表中的同一仓库。

要复制两者,您可以使用 [`regctl`](https://regclient.org/cli/regctl/),这是一个
支持镜像图像以及附加工件(例如
SBOM、漏洞报告和 SLSA 来源)的 OCI 感知 CLI。对于持续同步,
您可以使用 [`regsync`](https://regclient.org/cli/regsync/)。

### 使用 webhook 自动同步

要使外部注册表或系统与镜像的 Docker
加固镜像保持同步,并在更新发生时接收通知,您可以
在 Docker Hub 中的镜像
仓库上配置 [webhook](/docker-hub/repos/manage/webhooks)。webhook 会在
推送或更新新镜像标签时向您定义的 URL 发送 `POST` 请求。

例如,您可能会配置 webhook 以在
镜像新标签时调用 `https://ci.example.com/hooks/dhi-sync` 的 CI/CD 系统。由此 webhook 触发的
自动化可以从 Docker Hub 拉取更新的镜像
并将其推送到内部注册表,例如 Amazon ECR、Google Artifact
Registry 或 GitHub Container Registry。

其他常见的 webhook 用例包括:

- 触发验证或漏洞扫描工作流
- 签名或推广镜像
- 向下游系统发送通知

当 webhook 触发时,Docker Hub 会发送标准 [webhook
有效负载](/docker-hub/repos/manage/webhooks#example-webhook-payload)。对于
镜像的 DHI 仓库,有效负载还包括附加的
`dhi_metadata` 对象。此对象描述新
推送的构建与同一标签的先前构建之间的变化,包括漏洞
修复、包更改和配置更改。

> [!NOTE]
>
> Docker Hub 仅向镜像的 DHI 仓库的推送添加 `dhi_metadata`。
> 其他仓库上的 Webhook 提供标准有效负载。

每个 DHI 构建都会生成一个签名的更改日志证明。在 webhook 交付
时,Docker Hub 会检索推送镜像的更改日志并将其嵌入
有效负载中作为 `dhi_metadata`。

DHI 更改日志是按架构生成的,因此 `dhi_metadata` 是一个由
架构特定清单摘要键控的映射。多平台镜像
推送包含每个具有更改日志的平台的条目。将
摘要键与您关心的平台进行匹配,而不是假设单个
条目。

#### `dhi_metadata` 字段

每个平台条目包含以下字段。

| 字段 | 类型 | 描述 |
| :---- | :---- | :---- |
| `schema_version` | integer | `dhi_metadata` 架构的版本。 |
| `change_categories` | array of strings | 此构建中更改内容的高级摘要。请参阅[更改类别](#change-categories)。 |
| `previous_version` | object | 与之比较的先前构建。包含 `tag` 和 `digest`。 |
| `changes` | object | 与先前版本的详细差异。请参阅下表。 |

`changes` 对象包含:

| 字段 | 类型 | 描述 |
| :---- | :---- | :---- |
| `vulnerabilities_fixed` | array | 此构建中解决的 CVE。每个条目都有 `cve_id`、`severity`、`package` 和 `fixed_in_version`。 |
| `packages_updated` | array | 版本发生变化的包。每个条目都有 `name`、`type`、`old_version` 和 `new_version`。 |
| `packages_added` | array | 此构建中添加的包。每个条目都有 `name`、`type` 和 `version`。 |
| `packages_removed` | array | 此构建中删除的包。每个条目都有 `name`、`type` 和 `version`。 |
| `environment_variables_changed` | array | 环境变量的更改。每个条目都有 `change`、`key` 和 `from_value` 或 `to_value`(如适用)。 |
| `labels_changed` | array | 镜像标签的更改,格式与环境变量更改相同。 |
| `configuration_changed` | array | 其他镜像配置的更改。例如,入口点。 |

当更改类型没有条目时,其数组存在但为空,显示为 `[]`。

#### 更改类别

`change_categories` 提供构建的快速、机器可读的摘要。

| 值 | 含义 |
| :---- | :---- |
| `vulnerability_fix` | 构建解决一个或多个 CVE。请参阅 `changes.vulnerabilities_fixed`。 |
| `version_upgrade` | 一个或多个包的版本发生变化。请参阅 `changes.packages_updated`。 |
| `other` | 构建具有不属于上述任何类别的包、环境变量、标签或配置更改。 |

一个构建可以有多个类别。例如,修复 CVE
并升级包版本的构建会返回 `vulnerability_fix` 和
`version_upgrade`。完全没有更改的构建返回空数组。

#### 示例: 漏洞修复和版本升级

以下摘录显示了推送到镜像 DHI 仓库的 webhook 有效负载中的 `dhi_metadata` 对象。为了便于阅读,示例仅限于单个
平台和一部分更改。实际有效负载包含每个架构的一个
`dhi_metadata` 条目。

```json
{
  ...
  "dhi_metadata": {
    "sha256:04639747b6d72bcf1d0322f2a5b122ee76d963e31bb4a070891b25f15a5001c5": {
      "schema_version": 1,
      "change_categories": ["vulnerability_fix", "version_upgrade"],
      "previous_version": {
        "tag": "2-compat-fips-dev",
        "digest": "sha256:1738aa35838f520431c898b85d7cd60da71d8f997965287db4f3be27c1df32a1"
      },
      "changes": {
        "vulnerabilities_fixed": [
          {
            "cve_id": "CVE-2019-9192",
            "severity": "low",
            "package": "glibc",
            "fixed_in_version": "2.41-12+deb13u4+dhi0"
          },
          {
            "cve_id": "CVE-2018-20796",
            "severity": "low",
            "package": "glibc",
            "fixed_in_version": "2.41-12+deb13u4+dhi0"
          }
        ],
        "packages_updated": [
          {
            "name": "glibc",
            "type": "deb",
            "old_version": "2.41-12+deb13u4",
            "new_version": "2.41-12+deb13u4+dhi0"
          },
          {
            "name": "libc6",
            "type": "deb",
            "old_version": "2.41-12+deb13u4",
            "new_version": "2.41-12+deb13u4+dhi0"
          }
        ],
        "packages_added": [],
        "packages_removed": [],
        "environment_variables_changed": [],
        "labels_changed": [
          {
            "change": "changed",
            "key": "com.docker.dhi.chain-id",
            "from_value": "sha256:4567092c648d813b8c4c60c7d100fc34df817dd5cb4c7968e9a5c43bafb9e7a5",
            "to_value": "sha256:62d4e2090951e812a87fb599db362677f72dee095f85889ea56df63c0999b02a"
          }
        ],
        "configuration_changed": []
      }
    }
  }
}
```

#### 示例: 没有 CVE 的版本升级

当构建仅升级包版本时,`change_categories` 包含
`version_upgrade`,而 `vulnerabilities_fixed` 为空。

```json
{
  ...
  "dhi_metadata": {
    "sha256:2982980b6bb3cdedafa9377bcc37405c20ed48702deef11faf13ec99d596057d": {
      "schema_version": 1,
      "change_categories": ["version_upgrade"],
      "previous_version": {
        "tag": "5-fips-dev",
        "digest": "sha256:81355a1301ecc5f78dd87b68a284642d7b6bfbd86f3a37f3932fad7ecf1141e6"
      },
      "changes": {
        "vulnerabilities_fixed": [],
        "packages_updated": [
          {
            "name": "sqlite3",
            "type": "deb",
            "old_version": "3.46.1-7+deb13u2+dhi0",
            "new_version": "3.46.1-7+deb13u2+dhi1"
          }
        ],
        "packages_added": [],
        "packages_removed": [],
        "environment_variables_changed": [],
        "labels_changed": [],
        "configuration_changed": []
      }
    }
  }
}
```

### 使用 `regctl` 进行镜像示例

以下示例显示如何使用 `regctl` 将 Docker 加固
镜像的特定标签从 Docker Hub 镜像到其他注册表,以及其关联的
证明。您必须首先[安装
`regctl`](https://github.com/regclient/regclient)。

该示例假设您已按照上一节中的描述将 DHI 仓库镜像到 Docker Hub 上您组织的
命名空间。您可以通过相应更新 `SRC_ATT_REPO` 和
`SRC_REPO` 变量将相同的步骤应用于非镜像镜像。

1. 为您的特定环境设置环境变量。将
   占位符替换为实际值。

   在此示例中,您使用
   [组织访问令牌
   (OAT)](/security/access-tokens/organization-access-tokens) 作为 Docker 组织进行身份验证。OAT 必须对
   您要镜像的每个 DHI 仓库至少具有拉取访问权限。只有
   令牌范围内的仓库才可访问。或者,您可以
   使用具有 `read only` 访问权限的[个人访问令牌
   (PAT)](/security/access-tokens/personal-access-tokens) 作为 Docker Hub 用户进行身份验证。

   > [!WARNING]
   >
   > 以下示例出于演示目的直接在命令行上导出凭据。
   > 这会在您的 shell 历史记录
   > 和进程列表中暴露敏感令牌。在生产环境中,使用安全方法,例如
   > 从具有受限权限的文件读取、在运行时加载的环境文件
   > 或秘密管理工具。

   ```console
   $ export DOCKER_ORG="YOUR_DOCKER_ORG"
   $ export DOCKER_OAT="YOUR_DOCKER_OAT"
   $ export DEST_REG="registry.example.com"
   $ export DEST_REPO="mirror/dhi-python"
   $ export DEST_REG_USERNAME="YOUR_DESTINATION_REGISTRY_USERNAME"
   $ export DEST_REG_TOKEN="YOUR_DESTINATION_REGISTRY_TOKEN"
   $ export SRC_REPO="docker.io/${DOCKER_ORG}/dhi-python"
   $ export SRC_ATT_REPO="registry.scout.docker.com/${DOCKER_ORG}/dhi-python"
   $ export TAG="3.13-alpine3.21"
   ```

2. 通过 `regctl` 登录到 Docker Hub、包含
   证明的 Scout 注册表和您的目标注册表。

   ```console
   $ echo $DOCKER_OAT | regctl registry login -u "$DOCKER_ORG" --pass-stdin docker.io
   $ echo $DOCKER_OAT | regctl registry login -u "$DOCKER_ORG" --pass-stdin registry.scout.docker.com
   $ echo $DEST_REG_TOKEN | regctl registry login -u "$DEST_REG_USERNAME" --pass-stdin "$DEST_REG"
   ```

3. 使用 `--referrers` 和引用端点镜像镜像和证明:

   ```console
   $ regctl image copy \
        "${SRC_REPO}:${TAG}" \
        "${DEST_REG}/${DEST_REPO}:${TAG}" \
        --referrers \
        --referrers-src "${SRC_ATT_REPO}" \
        --referrers-tgt "${DEST_REG}/${DEST_REPO}" \
        --force-recursive
   ```

4. 验证工件是否已保留。

   首先,获取特定标签和平台的摘要。例如,`linux/amd64`。

   ```console
   DIGEST="$(regctl manifest head "${DEST_REG}/${DEST_REPO}:${TAG}" --platform linux/amd64)"
   ```

   列出附加的工件(SBOM、来源、VEX、漏洞报告)。

   ```console
   $ regctl artifact list "${DEST_REG}/${DEST_REPO}@${DIGEST}"
   ```

   或者,使用 `docker scout` 列出附加的工件。

   ```console
   $ docker scout attest list "registry://${DEST_REG}/${DEST_REPO}@${DIGEST}"
   ```

### 使用 `regsync` 进行持续镜像示例

`regsync` 自动从 Docker Hub 上您组织的镜像 DHI 仓库拉取并推送到您的外部注册表,包括证明。它
读取 YAML 配置文件并可以过滤标签。

以下示例使用同步 Node 24 和 Python
3.12 Debian 13 变体的 `regsync.yaml` 文件,排除 Alpine 和 Debian 12。

```yaml [regsync.yaml]
version: 1
# Optional: inline creds if not relying on prior CLI logins
# creds:
#   - registry: docker.io
#     user: <your-docker-org>
#     pass: "{{file \"/run/secrets/docker_oat\"}}"
#   - registry: registry.scout.docker.com
#     user: <your-docker-org>
#     pass: "{{file \"/run/secrets/docker_oat\"}}"
#   - registry: registry.example.com
#     user: <service-user>
#     pass: "{{file \"/run/secrets/dest_token\"}}"

sync:
  - source: docker.io/<your-org>/dhi-node
    target: registry.example.com/mirror/dhi-node
    type: repository
    fastCopy: true
    referrers: true
    referrerSource: registry.scout.docker.com/<your-org>/dhi-node
    referrerTarget: registry.example.com/mirror/dhi-node
    tags:
      allow: [ "24.*" ]
      deny: [ ".*alpine.*", ".*debian12.*" ]

  - source: docker.io/<your-org>/dhi-python
    target: registry.example.com/mirror/dhi-python
    type: repository
    fastCopy: true
    referrers: true
    referrerSource: registry.scout.docker.com/<your-org>/dhi-python
    referrerTarget: registry.example.com/mirror/dhi-python
    tags:
      allow: [ "3.12.*" ]
      deny: [ ".*alpine.*", ".*debian12.*" ]
```

要使用配置文件进行试运行,可以运行以下命令。
您必须首先[安装 `regsync`](https://github.com/regclient/regclient)。

```console
$ regsync check -c regsync.yaml
```

要使用配置文件运行同步:

```console
$ regsync once -c regsync.yaml
```

## 下一步

镜像后,请参阅[拉取 DHI](/dhi/how-to/use#pull-a-dhi) 以了解如何拉取和使用镜像镜像。
