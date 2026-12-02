---
title: 自定义 Docker 强化镜像或 chart
description: 学习如何自定义 Docker 强化镜像 (DHI) 和 chart。
outline:
  - 2
  - 4
---

# 自定义 Docker 强化镜像或 chart

> **订阅:** Docker 强化镜像 Select 或 Enterprise

当您拥有 DHI Select 或 DHI Enterprise 订阅时,可以使用 Docker Hub Web 界面自定义 Docker 强化镜像 (DHI) 和 chart 以满足您的特定需求。对于镜像,您可以选择基础镜像、添加软件包、添加 OCI 工件(如自定义证书或其他工具)以及配置设置。对于 chart,您可以自定义镜像和 chart 引用。

您的自定义会自动保持安全。当基础 Docker 强化镜像或 chart 收到安全补丁、您的 OCI 工件更新或您添加的[强化系统软件包](/dhi/how-to/hardened-packages)更新时,Docker 会在后台自动重新构建您的自定义内容。这确保了默认情况下的持续合规性和保护,无需手动操作。重新构建的工件会被签名并认证为与基础镜像和 chart 相同的 SLSA Build Level 3 标准,确保安全且可验证的供应链。

## 自定义 Docker 强化镜像

要向您的组织添加自定义的 Docker 强化镜像,组织所有者必须首先在 Docker Hub 上将 DHI 仓库[镜像](/dhi/how-to/mirror)到您的组织。仓库镜像后,任何有权访问镜像 DHI 仓库的用户都可以创建自定义镜像。

您可以使用 DHI CLI 或 Docker Hub Web 界面创建自定义内容。

<Tabs :tabs="[{label:'Docker Hub',value:'Docker Hub'},{label:'CLI',value:'CLI'},{label:'Terraform',value:'Terraform'}]">

<TabItem value="Docker Hub">

1. 登录到 [Docker Hub](https://hub.docker.com)。
1. 选择 **My Hub**。
1. 在命名空间下拉菜单中,选择拥有镜像 DHI 仓库的组织。
1. 选择 **Hardened Images** > **Manage** > **Mirrored Images**。
1. 对于要自定义的镜像 DHI 仓库,在最右侧列中选择菜单图标。
1. 选择 **Customize**。

   此时,屏幕上的说明将引导您完成自定义过程。您可以继续按照以下步骤了解更多详细信息。

1. 选择要自定义的一个或多个镜像和版本。

   选择多个镜像和版本时,所有选择必须共享相同的发行版和发行版版本。例如,您可以一起选择 `dhi-node:22_alpine3.23` 和 `dhi-python:3.13_alpine3.23`(都是 Alpine 3.23),但不能将 `dhi-node:22_debian` 与 Alpine 镜像混合,也不能混合不同的 Alpine 版本如 `alpine3.23` 和 `alpine3.22`。

1. 选择 **Next**。
1. 可选。添加软件包。

   1. 在软件包下拉菜单中,选择要添加到镜像的软件包。

      下拉菜单中可用的软件包是所选镜像变体的操作系统软件包。对于 3.23 及更高版本的基于 Alpine 的镜像,这些是由 Docker 从源代码构建的强化软件包,具有加密签名和完整的供应链安全性。对于 3.22 版本的基于 Alpine 的镜像和基于 Debian 的镜像,这些是标准系统软件包。

   1. 在 **OCI artifacts** 下拉菜单中,首先选择包含 OCI 工件镜像的仓库。然后,从该仓库中选择要使用的标签。最后,指定要从 OCI 工件镜像中包含的具体路径。

      OCI 工件是您之前构建并推送到与镜像 DHI 相同命名空间中的仓库的镜像。例如,您可以添加自定义根 CA 证书或包含所需工具的其他镜像,例如将 Python 添加到 Node.js 镜像。

      您可以向单个自定义添加多个 OCI 工件镜像。当您添加多个时,它们会按照您在 **OCI artifacts** 下拉菜单中添加的顺序应用。如果多个镜像包含具有相同路径的目录或文件,稍后添加的镜像会覆盖较早添加的镜像中的文件。为了管理这一点,您必须选择要包含的路径,并可选择排除每个 OCI 工件镜像的路径。这使您可以控制哪些文件包含在最终的自定义镜像中。

      默认情况下,不会从 OCI 工件镜像中包含任何文件。您必须明确包含所需的路径。在包含路径后,您可以明确排除其下的文件或目录。

      > [!NOTE]
      >
      > 当运行时必需的文件被 OCI 工件覆盖时,镜像构建仍会成功,但在运行镜像时可能会遇到问题。

      有关更多详细信息,请参阅 [OCI 工件](#oci-artifacts)。

   1. 在 **Files** 部分,您可以添加、编辑或删除文件。

      文件允许您向容器镜像添加静态内容,可以在运行时访问,例如配置文件或设置脚本。文件不会在构建过程中执行。这对于需要在启动前进行初始化的服务非常有用,例如设置脚本或向 `/var/lock` 或 `/out` 等目录写入文件。

      您必须指定以下内容:

      - 文件将放置的路径
      - 文件内容
      - 文件的 UID 和 GID 所有权
      - 文件的八进制文件权限

      > [!NOTE]
      >
      > 如果您组织的 DHI 订阅位于欧盟地区,**Files** 部分中的 **Add** 选项将显示为灰色。欧盟地区不支持文件内容。有关详细信息,请参阅 [欧盟数据驻留](/dhi/explore/eu-region)。

   1. 在 **Symlinks** 部分,您可以添加、编辑或删除符号链接。

      您必须指定以下内容:

      - 符号链接将放置的路径
      - 符号链接指向的源路径

      可选地,您可以指定符号链接的 UID 和 GID 所有权。

1. 选择 **Next: Configure** 以配置以下镜像设置:

   > [!NOTE]
   >
   > 当一次自定义多个镜像时,许多配置选项默认受到限制,可能不可用。

   1. 指定镜像将包含的[环境变量](/reference/dockerfile#env)及其值。
   1. 向镜像添加[标签](/reference/dockerfile#label)。
   1. 向镜像添加[注解](/build/metadata/annotations)。
   1. 指定要添加到镜像的用户。添加用户时,会自动为该用户创建一个具有 0755 权限的主目录。
   1. 指定要添加到镜像的用户组。
   1. 选择以哪个[用户](/reference/dockerfile#user)运行镜像。
   1. 向镜像添加 [`ENTRYPOINT`](/reference/dockerfile#entrypoint) 参数。这些参数会附加到基础镜像的入口点。
   1. 向镜像添加 [`CMD`](/reference/dockerfile#cmd) 参数。这些参数会附加到基础镜像的命令。
   1. 覆盖镜像的默认 (`/`) [工作目录](/reference/dockerfile#workdir)。
   1. 为自定义名称指定一个后缀,该后缀将附加到自定义镜像的标签。例如,如果您在自定义 `dhi-python:3.13` 镜像时指定 `custom`,自定义镜像将被标记为 `dhi-python:3.13_custom`。
   1. 选择镜像层的压缩格式。您可以在 **ZSTD**(默认)或 **GZIP** 压缩之间进行选择。**ZSTD** 通常提供更快的镜像拉取速度和更好的压缩比,但可能与旧软件存在兼容性问题。如果您需要与旧 Docker 版本兼容,请使用 **GZIP**。
   1. 选择要为其构建镜像的平台。您必须至少选择一个平台。

1. 选择 **Next: Review customization**。

1. 选择 **Create Customization**。

   会出现自定义的摘要。镜像可能需要一些时间来构建。构建完成后,它将出现在仓库的 **Tags** 选项卡中,您的团队成员可以像拉取任何其他镜像一样拉取它。

</TabItem>

<TabItem value="CLI">

使用您的 Docker 凭据或具有 **Read & Write** 权限的[个人访问令牌 (PAT)](/security/access-tokens/personal-access-tokens),或[组织访问令牌 (OAT)](/security/access-tokens/organization-access-tokens) 通过 `docker login` 进行身份验证。使用 OAT 时,可用操作取决于令牌的权限范围:

- 要列出或获取自定义内容,或查看构建日志,OAT 必须对目标仓库具有读取(拉取)访问权限。结果限定在 OAT 可以访问的仓库范围内。
- 要创建、更新或删除自定义内容,OAT 必须对目标仓库具有推送访问权限。批量操作需要对每个引用的目标仓库具有推送访问权限。

OIDC 凭据遵循相同的目标仓库权限用于自定义查询和变更:读取和构建日志需要拉取访问权限,更改需要推送访问权限。拉取已构建的自定义镜像和读取其认证也需要拉取访问权限。请参阅[使用 OIDC 读取 DHI 镜像和认证](/dhi/how-to/use#authenticate-with-oidc-in-github-actions)。

使用 [`docker dhi customization`](/reference/cli/docker/dhi/customization/) 命令:

```console
# 准备单个自定义脚手架
$ docker dhi customization prepare golang 1.25 \
  --org my-org \
  --destination my-org/dhi-golang \
  --name "golang with git" \
  > my-customization.yaml

# 准备批量自定义脚手架(通过 stdin 传递 JSON 数组)
$ echo '[{"destination":"my-org/dhi-golang","tag-definition-id":"golang/alpine-3.23/1.24-dev"}]' \
  | docker dhi customization prepare --name "golang with git" --org my-org \
  > my-customization.yaml

# 创建自定义
$ docker dhi customization create my-customization.yaml --org my-org

# 列出自定义
$ docker dhi customization list --org my-org

# 按名称、仓库或源筛选自定义
$ docker dhi customization list --org my-org --filter git
$ docker dhi customization list --org my-org --repo dhi-golang
$ docker dhi customization list --org my-org --source golang

# 按 ID 获取自定义
$ docker dhi customization get <id> --org my-org

# 更新自定义
$ docker dhi customization edit my-customization.yaml --org my-org

# 按 ID 删除自定义
$ docker dhi customization delete <id> --org my-org

# 不带确认提示的删除
$ docker dhi customization delete <id> --org my-org --force
```

有关所有 YAML 字段的完整参考,请参阅[镜像自定义 YAML 文件](#image-customization-yaml-file)。

</TabItem>

<TabItem value="Terraform">

您可以使用 [DHI Terraform 提供程序](/dhi/tools/terraform)将 DHI 自定义作为基础设施即代码进行管理。如果您尚未配置提供程序,请参阅 [DHI Terraform 提供程序](/dhi/tools/terraform)获取设置说明。

为每个自定义定义一个 `dhi_customization` 资源:

```hcl
resource "dhi_customization" "golang_with_git" {
  name              = "golang with git"
  source            = "dhi/golang"
  destination       = "my-org/dhi-golang"
  tag_definition_id = "golang/alpine-3.23/1.25"
  platforms         = ["linux/amd64"]

  contents {
    packages = ["git", "curl"]
  }
}
```

`dhi_customization` 资源还支持 `accounts`、`file`、`symlink`、`labels`、`annotations`、`environment`、`entrypoint`、`cmd`、`working_directory` 和 `compression` 的可选设置。要将一个自定义应用于多个标签定义,请使用 `target` 块而不是 `source`、`destination` 和 `tag_definition_id`。

运行 `terraform apply` 创建自定义。

要编辑自定义,更新资源配置并运行 `terraform apply`。要删除自定义,移除资源并运行 `terraform apply`。

有关资源属性的完整列表,请参阅 [Terraform Registry 文档](https://registry.terraform.io/providers/docker-hardened-images/dhi/latest/docs/resources/customization)。

> [!NOTE]
>
> Terraform 提供程序不支持监控自定义构建。使用 Docker Hub Web 界面或 DHI CLI 监控构建。

</TabItem>

</Tabs>

### 镜像自定义 YAML 文件

使用 CLI 时,自定义在 YAML 文件中定义。使用 `docker dhi customization prepare` 生成包含所有可用字段和注释示例的脚手架。编辑文件以描述您想要的内容,然后将其传递给 `docker dhi customization create`。

该文件包含两部分:标识自定义及其目标的前言,以及指定要更改内容的配置部分。

#### 关于 `id` 字段

`id` 字段在您运行 `docker dhi customization create` 时由 Docker Hub 自动分配。创建新自定义时,完全省略 `id`。它是只读的。

要查找现有自定义的 ID,请运行:

```console
$ docker dhi customization list --org my-org
```

`id` 出现在输出中以及通过 `docker dhi customization get <id> --org my-org` 检索的文件中。它让 `docker dhi customization edit` 识别要更新的自定义。来自 `docker dhi customization prepare` 的脚手架不包含 `id`,这是预期的。

#### 设置目标

每个自定义文件中都需要 `name` 和 `targets` 字段。`targets` 数组指定自定义应用于哪些镜像版本。对于单镜像自定义使用单个条目,对于将相同配置应用于多个镜像的批量自定义使用多个条目。

```yaml
name: golang with git

targets:
  - destination: my-org/dhi-golang
    tag_definition_id: golang/alpine-3.23/1.25
```

| 字段 | 描述 |
|:---|:---|
| `name` | 人类可读的名称。仅使用字母、数字和空格。转换为小写并用连字符连接后,它成为镜像标签后缀。例如,`golang with git` 生成以 `_golang-with-git` 结尾的标签。创建自定义后无法更改名称。`docker dhi customization edit` 忽略与现有名称不同的 `name`。 |
| `targets[].destination` | Docker Hub 中的目标仓库,例如 `my-org/dhi-golang`。 |
| `targets[].tag_definition_id` | 要自定义的标签定义,例如 `golang/alpine-3.23/1.25`。使用 `docker dhi customization prepare` 和 tab 补全来查找有效值。 |

> [!NOTE]
>
> 当 `targets` 有多个条目时,不支持字段 `accounts`、`entrypoint`、`cmd` 和 `working-directory`。包含它们会导致 `docker dhi customization create` 返回错误。

#### 添加软件包

要在自定义镜像中安装其他操作系统软件包,请在 `contents.packages` 下列出它们。可用的软件包取决于基础镜像变体。

```yaml
contents:
  packages:
    - git
    - curl
```

#### 添加 OCI 工件

要将其他文件层叠到自定义镜像中,例如自定义证书、内部工具或配置文件,请在 `contents.artifacts` 下列出 OCI 工件镜像。

```yaml
contents:
  artifacts:
    - name: my-org/my-certs:latest
      includes:
        - etc/ssl/certs
      excludes:
        - etc/ssl/certs/old
```

| 字段 | 描述 |
|:---|:---|
| `name` | OCI 工件的镜像引用。必须与镜像 DHI 位于同一 Docker Hub 命名空间中。 |
| `includes` | 从工件复制的路径。默认不包含任何文件。您必须至少列出一个路径。 |
| `excludes` | 应用 `includes` 后要排除的路径。 |

要了解有关 OCI 工件的更多信息,包括如何创建它们、最佳实践以及环境变量的行为方式,请参阅 [OCI 工件](#oci-artifacts)。

#### 向镜像注入文件

要在构建时添加静态文件,例如配置文件或启动脚本,请使用 `paths` 字段。文件作为静态内容添加,在构建期间不执行。

```yaml
paths:
  - path: /etc/myconfig
    contents: |
      key=value
    mode: "0644"
    uid: 0
    gid: 0
```

| 字段 | 描述 |
|:---|:---|
| `path` | 文件将放置在镜像中的绝对路径。 |
| `contents` | 文件内容。对于多行内容,使用 YAML 块标量 (`\|`)。 |
| `mode` | 八进制文件权限,例如 `"0644"`。引用该值以防止 YAML 将前导零视为八进制表示法。 |
| `uid` | 文件所有者的用户 ID。必需。 |
| `gid` | 文件所有者的组 ID。必需。 |

> [!NOTE]
>
> 如果您组织的 DHI 订阅位于欧盟地区,则无法在 `paths` 字段中使用 `contents` 添加文件。欧盟地区不支持文件内容。有关详细信息,请参阅 [欧盟数据驻留](/dhi/explore/eu-region)。

#### 配置用户账户

要向镜像添加用户或组,或更改容器以哪个用户运行,请使用 `accounts` 字段。

> [!NOTE]
>
> 不支持批量自定义(多个 `targets`)。

```yaml
accounts:
  root: true
  runs-as: nonroot
  users:
    - name: nonroot
      uid: 65532
      gid: 65532
  groups:
    - name: nonroot
      gid: 65532
      members:
        - nonroot
```

| 字段 | 描述 |
|:---|:---|
| `root` | 是否启用 root 用户。默认为 `false`。如果 `runs-as` 设置为 `root`,则必需。 |
| `runs-as` | 容器运行时使用的默认用户。 |
| `users[].name` | 用户名。必需。 |
| `users[].uid` | 用户 ID。必需。 |
| `users[].gid` | 主组 ID。可选。 |
| `groups[].name` | 组名称。必需。 |
| `groups[].gid` | 组 ID。必需。 |
| `groups[].members` | 要添加到此组的用户名。可选。 |

#### 设置环境变量

要在镜像中添加或覆盖环境变量,请使用 `environment` 字段。这些变量会与基础镜像的现有环境合并,不会替换它。

```yaml
environment:
  MY_VAR: my_value
  DEBUG: "false"
```

引用 YAML 解析器会解释为非字符串类型的值,例如 `"false"`、`"0"` 和 `"null"`。变量不能有空值。要保留基础镜像中的变量,请将其省略。

#### 设置标签和注解

要向镜像添加 OCI 元数据,请使用 `labels` 和 `annotations`。标签存储在镜像配置中;注解存储在镜像清单中。在适用的情况下使用 [OCI 标准键](https://specs.opencontainers.org/image-spec/annotations/)。

```yaml
labels:
  org.opencontainers.image.authors: your-email@example.com
  org.opencontainers.image.version: "1.0.0"

annotations:
  org.opencontainers.image.title: Custom hardened image
  org.opencontainers.image.description: Customized Docker Hardened Image
```

#### 覆盖入口点和命令

要更改容器的启动方式,请使用 `entrypoint` 和 `cmd`。设置任一字段都会替换基础镜像的现有值,因此请包含您仍然需要的任何继承参数。要更改工作目录,请使用 `working-directory`。

> [!NOTE]
>
> 不支持批量自定义(多个 `targets`)。

```yaml
entrypoint:
  - /docker-entrypoint.sh

cmd:
  - /bin/bash

working-directory: /app
```

`entrypoint` 和 `cmd` 列表不能为空或包含空参数,`working-directory` 不能为空。要保留基础镜像的值,请省略该字段。

#### 设置平台和压缩

要为多种架构构建,请在 `platforms` 下列出它们。至少需要一个平台。

```yaml
platforms:
  - linux/amd64
  - linux/arm64
```

要控制层压缩,请设置 `compression`。`ZSTD`(默认)提供更好的压缩和更快的拉取速度。对于与旧工具的兼容性,使用 `GZIP`。

```yaml
compression: ZSTD
```

来自 `docker dhi customization prepare` 的脚手架设置 `compression: ZSTD`。要不设置压缩,请删除该行。

## OCI 工件

在 DHI 自定义中,OCI 工件是包含您想要层叠到镜像中的文件的 Docker 镜像,例如自定义证书、内部工具或配置文件。

### 创建 OCI 工件镜像

保持工件镜像尽可能小,仅包含必要的文件。

例如,要将自定义根 CA 证书作为受信任 CA 捆绑包的一部分分发,您可以使用多阶段构建。这种方法使用系统注册您的证书并输出更新的 CA 捆绑包,可以提取到最小的最终镜像中:

```dockerfile
# syntax=docker/dockerfile:1

FROM dhi.io/bash:5-dev AS certs

ENV DEBIAN_FRONTEND=noninteractive

RUN mkdir -p /usr/local/share/ca-certificates/my-rootca
COPY certs/rootCA.crt /usr/local/share/ca-certificates/my-rootca

RUN update-ca-certificates

FROM scratch
COPY --from=certs /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
```

您可以遵循此模式创建其他 OCI 工件,例如包含您想要包含在自定义 DHI 中的工具或库的镜像。在第一阶段安装必要的工具或库,然后将相关文件复制到使用 `FROM scratch` 的最终阶段。这确保您的 OCI 工件最小且仅包含必要的文件。

为了使 OCI 工件在 DHI 自定义中可用,它必须构建并推送到与镜像 DHI 仓库相同命名空间中的仓库。

如果您要为多个平台(如 `linux/amd64` 和 `linux/arm64`)自定义 DHI,请使用 `--platform` 标志为所有平台构建 OCI 工件:

```console
$ docker buildx build --platform linux/amd64,linux/arm64 \
  -t <your-namespace>/my-oci-artifact:latest \
  --push .
```

这创建一个可用于每个平台的单一镜像清单。自定义构建系统在构建每个自定义镜像时会自动选择正确的平台变体。

> [!IMPORTANT]
>
> 自定义 UI 只允许您选择所有添加的 OCI 工件中都可用的平台。如果任何 OCI 工件缺少某个平台,您将无法为自定义选择该平台。

一旦推送到组织命名空间中的仓库,当您选择要添加到自定义 Docker 强化镜像的 OCI 工件时,OCI 工件会自动出现在自定义工作流中。

### 环境变量

当您在自定义中包含 OCI 工件时,这些工件中定义的环境变量会合并到最终镜像中。合并遵循以下规则:

- 您的自定义环境设置优先。仅当相应键在您的自定义中不存在或为空时,才应用工件的变量。
- `PATH` 是例外。工件 `PATH` 条目添加到现有 `PATH` 的前面,在运行时获得优先权。

这与 Dockerfile 中的 `COPY --from` 不同,后者复制文件而不继承源镜像的环境变量。要避免继承环境变量,请使用 `FROM scratch` 最终阶段构建工件。请参阅[创建 OCI 工件镜像](#create-an-oci-artifact-image)。

### 最佳实践

创建用于 DHI 自定义的 OCI 工件时,请遵循以下最佳实践:

- 使用多阶段构建:在构建器阶段构建或安装依赖项,然后仅将必要的文件复制到 `FROM scratch` 最终阶段。这保持了 OCI 工件的最小化,并避免将构建器镜像的环境变量继承到自定义中。

- 仅包含必要的文件:OCI 工件应仅包含需要添加到自定义镜像的文件。避免包含软件包管理器、shell 或其他在最终镜像中不会使用的实用程序。

- 匹配目标平台:为您计划在自定义中使用的所有平台构建 OCI 工件。在需要时使用 `docker buildx build --platform` 创建多平台镜像。

- 使用特定标签:使用特定版本或日期(如 `v1.0` 或 `20250101`)标记 OCI 工件,而不是仅依赖 `latest`。这确保可重现的构建,并使跟踪哪些工件用于哪些自定义变得更容易。

- 启用不可变标签:考虑为 OCI 工件仓库启用[不可变标签](/docker-hub/repos/manage/hub-images/immutable-tags)。这可以防止意外覆盖,并确保 OCI 工件的每个版本保持不变,从而提高自定义的可重现性和可靠性。

## 自定义 DHI Helm chart

您可以自定义 DHI Helm chart 以满足组织的特定需求。使用 Docker Hub Web 界面或 DHI CLI,您可以修改镜像和 chart 引用,使其指向 `dhi.io` 上的默认镜像和 chart、镜像的镜像或您创建的自定义镜像和 chart。这使您可以创建一个自定义的、安全构建的 chart,其引用指向存储在 Docker Hub 中的镜像和 chart。DHI 默认安全打包引用您仓库的自定义 Helm chart。

要自定义引用,组织所有者必须在 Docker Hub 上将 DHI chart 仓库[镜像](/dhi/how-to/mirror)到您的组织。指向 `dhi.io` 的引用不需要镜像。要将引用指向镜像的镜像、自定义镜像或自定义 chart,您的组织还需要该仓库的镜像。

每个 Helm chart 仓库可以创建一个 chart 自定义。这与镜像自定义不同,镜像自定义可以为每个仓库创建多个自定义。如果您需要进行更改,可以编辑现有自定义。或者,您可以再次镜像相同的 Helm chart 仓库,并为新镜像添加新的自定义。

> [!NOTE]
>
> 您可以像使用标准 Helm 工具和实践(例如 `values.yaml` 文件)自定义任何其他 Helm chart 一样,在 Docker Hub 之外自定义 Docker 强化镜像 chart。以下说明描述了如何使用 Docker Hub 或 DHI CLI 自定义 chart 的引用。

要在镜像后自定义 Docker 强化镜像 Helm chart:

1. 登录到 [Docker Hub](https://hub.docker.com)。
1. 选择 **My Hub**。
1. 在命名空间下拉菜单中,选择拥有镜像 DHI 仓库的组织。
1. 选择 **Hardened Images** > **Manage** > **Mirrored Helm charts**。
1. 对于要自定义的镜像 DHI 仓库,选择 **Name**。
1. 选择 **Customizations** 选项卡。
1. 选择 **Create customization**。

   此时,屏幕上的说明将引导您完成自定义过程。您可以继续按照以下步骤了解更多详细信息。

1. 选择要自定义的 Helm chart 版本,然后选择 **Next**。

   您一次只能自定义一个 Helm chart 版本。

1. 在 **Helm chart references** 步骤中,为 chart 的每个依赖项设置 **Source**:

   - **DHI registry (dhi.io)**:chart 从 `dhi.io` 拉取依赖项的默认版本。
   - **Mirrored / customized**:chart 从组织中的仓库拉取依赖项。选择 **Repository**,然后从 **Customized versions** 或 **Mirrored versions** 中选择 **Version**。当您的组织有依赖项仓库的镜像时,此选项可用。子 chart 只能使用自定义版本。

   如果您选择的版本与依赖项的默认发行版不同,Docker Hub 会显示警告,因为不匹配可能会在使用 chart 时导致问题。

1. 输入自定义名称。

   Docker Hub 使用该名称作为自定义标签的后缀。例如,名称 `Testing` 添加后缀 `-testing`。

1. 选择 **Next**,查看自定义并创建它。

### Helm chart 自定义 YAML 文件

使用 CLI 时,Helm chart 自定义使用与镜像自定义相同的 `prepare` / `create` 工作流,但配置部分使用 `variable_mappings` 而不是镜像字段。

使用 chart 仓库和标签定义运行 `prepare` 以生成脚手架。脚手架列出了指向 `dhi.io` 的 chart 的每个变量,其他选项已注释掉。

```console
$ docker dhi customization prepare redis-chart redis/helm/23 \
    --destination my-org/dhi-redis-chart \
    --name "my redis" \
    --org my-org \
    > customization.yaml
```

使用 `variable_mappings` 设置 chart 中每个引用的指向位置。以下 Redis chart 示例在 `dhi.io` 上保留两个引用,指向一个自定义镜像,并指向一个镜像的镜像:

```yaml
name: my redis

targets:
  - destination: my-org/dhi-redis-chart
    tag_definition_id: redis/helm/23

variable_mappings:
  # 保留来自 dhi.io 的 chart 默认镜像。
  - variable_name: BASH_REFERENCE
  - variable_name: KUBECTL_REFERENCE

  # 指向自定义镜像。
  - variable_name: REDIS_EXPORTER_REFERENCE
    repository: my-org/dhi-redis-exporter
    customization_id: "<redis-exporter-customization-id>"

  # 指向镜像的镜像。
  - variable_name: REDIS_REFERENCE
    repository: my-org/dhi-redis
    tag_definition_id: redis/debian-13/8.10-compat
```

| 字段 | 描述 |
|:---|:---|
| `variable_mappings[].variable_name` | 要设置的 chart 变量。将 chart 的每个变量列出一次,不要更改名称。仅有名称的变量指向 `dhi.io`。 |
| `variable_mappings[].repository` | 组织中要拉取的仓库。如果省略,命名空间默认为您的组织。与 `tag_definition_id` 或 `customization_id` 一起使用时必需。 |
| `variable_mappings[].tag_definition_id` | 要使用的镜像的镜像的标签定义。设置此字段或 `customization_id`,但不能同时设置两者。子 chart 不能使用标签定义。 |
| `variable_mappings[].customization_id` | 要使用的自定义的 ID。设置此字段或 `tag_definition_id`,但不能同时设置两者。 |

Helm chart 自定义支持单个目标。

使用 `reference_mappings` 创建的自定义仍然可以使用 `reference_mappings` 进行编辑,但您无法将它们转换为 `variable_mappings`。要使用 `variable_mappings`,请创建一个自定义。

## 监控自定义构建

创建自定义后,您可以通过 Docker Hub 或 DHI CLI 跟踪构建状态并查看日志。

<Tabs :tabs="[{label:'Docker Hub',value:'Docker Hub'},{label:'CLI',value:'CLI'}]">

<TabItem value="Docker Hub">

1. 登录到 [Docker Hub](https://hub.docker.com)。
2. 选择 **My Hub**。
3. 在命名空间下拉菜单中,选择您的组织。
4. 选择 **Hardened Images** > **Manage**。
5. 选择 **Customizations** 选项卡。

</TabItem>

<TabItem value="CLI">

列出自定义的构建:

```console
$ docker dhi customization build list <customization-id> --org my-org
```

获取特定构建的详细信息:

```console
$ docker dhi customization build get <customization-id> <build-id> --org my-org
```

查看构建日志:

```console
$ docker dhi customization build logs <customization-id> <build-id> --org my-org
```

</TabItem>

</Tabs>

## 编辑或删除自定义

<Tabs :tabs="[{label:'Docker Hub',value:'Docker Hub'},{label:'CLI',value:'CLI'}]">

<TabItem value="Docker Hub">

1. 登录到 [Docker Hub](https://hub.docker.com)。
2. 选择 **My Hub**。
3. 在命名空间下拉菜单中,选择拥有镜像仓库的组织。
4. 选择 **Hardened Images** > **Manage**。
5. 选择 **Customizations**。

6. 对于要管理的自定义 DHI 仓库,在最右侧列中选择菜单图标。
   在此处,您可以:

   - **Edit**:编辑自定义。
   - **Create new**:基于源仓库创建新的自定义。
   - **Delete**:删除自定义。

7. 按照屏幕上的说明完成编辑或删除。

</TabItem>

<TabItem value="CLI">

要编辑自定义,更新您的 YAML 文件并运行:

```console
$ docker dhi customization edit my-customization.yaml --org my-org
```

YAML 文件必须包含 `id` 字段以标识要更新的自定义。要查找 ID,请运行 `docker dhi customization list --org my-org`。

要按 ID 删除自定义:

```console
$ docker dhi customization delete <id> --org my-org
$ docker dhi customization delete <id> --org my-org --force
```

`--force` 标志会跳过确认提示。

</TabItem>

</Tabs>
