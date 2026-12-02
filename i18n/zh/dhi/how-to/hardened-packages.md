---
title: 使用加固系统包
description: 了解如何在镜像中使用和验证 Docker 的加固系统包。
---

# 使用加固系统包

Docker 加固系统包是由 Docker 从源代码构建的。这通过消除可能被篡改的公共包的风险,确保整个镜像堆栈的供应链完整性。

访问加固包的权限因订阅而异:

- **DHI Community**: 在基础镜像中包含加固包。可以配置公共包仓库,以便在自定义镜像中访问相同的包。
- **DHI Select**: 包括所有 Community 包,以及通过镜像自定义 UI 访问额外的合规特定包(如 FIPS 变体)和 Docker 修补包。
- **DHI Enterprise**: 包括所有 Select 包,以及直接在您自己的镜像中配置企业包仓库的能力,以完全访问合规和安全修补包。

要浏览 Docker 公共加固包仓库中当前可用的包,请参阅以下索引:

- [Debian 包索引](https://dhi.io/deb/debian/main/index.html)
- [Alpine 包索引](https://dhi.io/apk/alpine/v3.24/main/index.html)

Docker 不断添加新的加固包。如果您需要的包尚未可用,您可以[在 DHI 目录仓库中请求它](https://github.com/docker-hardened-images/catalog/issues)。

## 内置包

Docker 加固镜像 (DHI) 的受支持发行版会自动包含加固系统包。无需额外配置。只需正常拉取和使用镜像即可。

这些镜像中的所有包都由 Docker 从源代码构建,保持与基础镜像本身相同的安全标准。

## 向镜像添加加固包

您可以通过以下两种方式向自己的镜像添加加固包。

### 通过镜像自定义添加包

> **订阅:** Docker Hardened Images Select 或 Enterprise

使用 DHI Select 或 DHI Enterprise 自定义 Docker 加固镜像时,您可以通过自定义界面为基于 Alpine 的镜像添加加固包。按照步骤[创建镜像自定义](/dhi/how-to/customize#create-an-image-customization),并在自定义过程中选择加固包。

### 配置包管理器

您可以配置包管理器从 Docker 的加固包仓库拉取。这使您可以在自己的镜像中安装加固包。

#### 公共仓库

要在自己的镜像中使用 Docker 的公共加固包仓库,请在 Dockerfile 中配置包管理器以安装 DHI 签名密钥并添加 DHI 仓库。

配置过程包括三个步骤:

1. 安装[签名密钥](https://github.com/docker-hardened-images/keyring)
2. 配置包仓库
3. 更新并安装包

<Tabs :tabs="[{label:'Alpine',value:'Alpine'},{label:'Debian',value:'Debian'}]" group-id="os">

<TabItem value="Alpine">

以下示例显示如何在 Dockerfile 中配置 Alpine 包管理器以使用 Docker 的公共加固包仓库:

```dockerfile
FROM alpine:3.23

# 安装签名密钥
RUN cd /etc/apk/keys && \
    wget https://dhi.io/keyring/dhi-apk@docker-0F81AD7700D99184.rsa.pub

# 用加固包仓库替换默认仓库
RUN echo "https://dhi.io/apk/alpine/v3.23/main" > /etc/apk/repositories

# 更新并安装包
RUN apk update && \
    apk add libpng
```

在基础镜像标签和仓库 URL 中都将 `3.23` 替换为您的 Alpine 版本。
支持的版本包括 Alpine 3.23 和 3.24。

要验证配置,构建并运行镜像:

```console
$ docker build -t myapp:latest .
$ docker run -it myapp:latest sh
```

在容器内,检查配置的仓库:

```console
/ # cat /etc/apk/repositories
https://dhi.io/apk/alpine/v3.23/main
```

这确保所有包都从 Docker 的加固仓库安装。

</TabItem>

<TabItem value="Debian">

以下示例显示如何在 Dockerfile 中配置 Debian 包管理器以使用 Docker 的公共加固包仓库:

```dockerfile
FROM debian:trixie-slim

# 安装签名密钥
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates curl gnupg \
    && rm -rf /var/lib/apt/lists/*
RUN curl -fsSL https://dhi.io/keyring/dhi-deb-gpg.D46852F6925E9F71.key \
    | gpg --dearmor -o /usr/share/keyrings/dhi-deb.gpg

# 添加加固包仓库
RUN echo "deb [signed-by=/usr/share/keyrings/dhi-deb.gpg] https://dhi.io/deb/debian/main trixie main" \
    > /etc/apt/sources.list.d/dhi.list

# 更新并安装包
RUN apt-get update && apt-get install -y jq \
    && rm -rf /var/lib/apt/lists/*
```

要验证配置,构建并运行镜像:

```console
$ docker build -t myapp:latest .
$ docker run -it myapp:latest bash
```

在容器内,检查配置的仓库:

```console
root@myapp:/# cat /etc/apt/sources.list.d/dhi.list
deb [signed-by=/usr/share/keyrings/dhi-deb.gpg] https://dhi.io/deb/debian/main trixie main
```

当 DHI 仓库携带包的加固版本时,`apt` 会自动优先选择它而不是上游 Debian 版本。您可以使用 `apt-cache policy <package>` 确认这一点,它会显示一个候选包,其版本后缀为 `+dhi` 或 `dhi`,来源于 `https://dhi.io/deb/debian/main`。

并非每个 Debian 包都作为加固系统包提供。当包不在 DHI 仓库中时,`apt` 会透明地回退到基础镜像中配置的上游 Debian 镜像。

</TabItem>

</Tabs>

从 Docker 加固镜像仓库安装的所有包都由 Docker 从源代码构建,并包含完整的来源证明。

#### 企业仓库

> **订阅:** Docker Hardened Images Enterprise

使用 DHI Enterprise,您可以访问一个额外的包仓库,其中包含用于合规变体(如 FIPS)的加固包,以及额外的安全补丁。

配置过程包括五个步骤:

1. 安装[签名密钥](https://github.com/docker-hardened-images/keyring)
2. 配置基础包仓库
3. 添加企业安全仓库
4. 使用身份验证配置包安装
5. 使用 DHI CLI 将凭据作为密钥传递来构建镜像

<Tabs :tabs="[{label:'Alpine',value:'Alpine'},{label:'Debian',value:'Debian'}]" group-id="os">

<TabItem value="Alpine">

以下示例显示如何在 Dockerfile 中配置 Alpine 包管理器以使用 Docker 的企业加固包仓库:

```dockerfile
FROM alpine:3.23

# 安装签名密钥
RUN cd /etc/apk/keys && \
    wget https://dhi.io/keyring/dhi-apk@docker-0F81AD7700D99184.rsa.pub

# 用加固包仓库替换默认仓库
RUN echo "https://dhi.io/apk/alpine/v3.23/main" > /etc/apk/repositories

# 更新并安装企业配置包以添加安全仓库
RUN apk update && \
    apk add dhi-enterprise-conf

# 使用身份验证从安全仓库安装包
RUN --mount=type=secret,id=http_auth \
    HTTP_AUTH="$(cat /run/secrets/http_auth)" \
    apk update && \
    apk add openssl-fips
```

使用作为构建密钥安全传递的身份验证来构建镜像:

```console
$ docker dhi auth apk > http_auth.txt
$ docker build --secret id=http_auth,src=http_auth.txt -t myapp-enterprise:latest .
$ rm http_auth.txt
```

`--secret` 标志在构建期间安全地挂载身份验证凭据,而不将它们存储在镜像层或元数据中。

</TabItem>

<TabItem value="Debian">

以下示例显示如何在 Dockerfile 中配置 Debian 包管理器以使用 Docker 的企业加固包仓库。在 `/etc/apt/auth.conf.d/dhi.conf` 处挂载凭据;`apt` 在模式为 `0600` 时自动读取 `/etc/apt/auth.conf.d/` 中的文件:

```dockerfile
FROM debian:trixie-slim

# 安装签名密钥
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates curl gnupg \
    && rm -rf /var/lib/apt/lists/*
RUN curl -fsSL https://dhi.io/keyring/dhi-deb-gpg.D46852F6925E9F71.key \
    | gpg --dearmor -o /usr/share/keyrings/dhi-deb.gpg
RUN curl -fsSL https://dhi.io/keyring/dhi-deb-sec-gpg.D46852F6925E9F71.key \
    | gpg --dearmor -o /usr/share/keyrings/dhi-deb-sec.gpg

# 添加加固包仓库和企业安全仓库
RUN echo "deb [signed-by=/usr/share/keyrings/dhi-deb.gpg] https://dhi.io/deb/debian/main trixie main" \
    > /etc/apt/sources.list.d/dhi.list
RUN echo "deb [signed-by=/usr/share/keyrings/dhi-deb-sec.gpg] https://dhi.io/deb/debian/security trixie main" \
    > /etc/apt/sources.list.d/dhi-sec.list

# 使用身份验证从安全仓库安装包
RUN --mount=type=secret,id=netrc,target=/etc/apt/auth.conf.d/dhi.conf,mode=0600 \
    apt-get update && apt-get install -y openssl \
    && rm -rf /var/lib/apt/lists/*
```

通过环境变量安全地将凭据作为构建密钥传递来构建镜像:

```console
$ NETRC=$(docker dhi auth deb) docker build \
    --secret id=netrc,env=NETRC \
    -t myapp-enterprise:latest .
```

`--secret id=netrc,env=NETRC` 形式在构建期间安全地挂载身份验证凭据,而不将它们存储在镜像层或元数据中。

</TabItem>

</Tabs>

## 验证包

每个加固包都经过加密签名并包含证明其来源和构建完整性的元数据。您可以验证签名并查看元数据,以确保您的包来自 Docker 的可信构建基础设施。

### 查看包元数据

要查看有关加固包的信息:

<Tabs :tabs="[{label:'Alpine',value:'Alpine'},{label:'Debian',value:'Debian'}]" group-id="os">

<TabItem value="Alpine">

```console
$ apk info -L <package-name>
```

</TabItem>

<TabItem value="Debian">

```console
$ dpkg -L <package-name>
```

</TabItem>

</Tabs>

这显示包中包含的文件及其元数据。

### 验证包签名

加固包由 Docker 加密签名。当您按照前面所述安装签名密钥并配置包管理器时,包管理器会在安装期间自动验证签名。

如果包未能通过签名验证,包管理器将拒绝安装它,从而保护您免受被篡改或受损包的影响。

### 构建来源证明和加密验证

Docker 加固包由 Docker 的可信基础设施构建,并包含可验证的元数据和加密签名。

要查看已安装包的元数据:

<Tabs :tabs="[{label:'Alpine',value:'Alpine'},{label:'Debian',value:'Debian'}]" group-id="os">

<TabItem value="Alpine">

```console
$ apk info -a <package-name>
```

</TabItem>

<TabItem value="Debian">

```console
$ apt-cache show <package-name>
```

</TabItem>

</Tabs>

或者在安装之前查看包的元数据:

<Tabs :tabs="[{label:'Alpine',value:'Alpine'},{label:'Debian',value:'Debian'}]" group-id="os">

<TabItem value="Alpine">

```console
$ apk fetch --stdout <package-name> | tar -xzO .PKGINFO
```

</TabItem>

<TabItem value="Debian">

```console
$ apt-get download <package-name>
$ dpkg-deb -I <package-name>_*.deb
```

</TabItem>

</Tabs>

包签名密钥确保包在构建后未被篡改。当您安装签名密钥并配置包管理器时,所有包在安装前都会自动验证。

### 包证明

每个加固包都包含自己的证明,类似于[镜像证明](/dhi/how-to/verify)。这些证明为各个包提供来源和构建信息,允许您追溯供应链到包级别。

您可以通过首先从镜像的 SLSA 来源证明中提取包信息,然后使用包摘要访问其证明来检索包证明。

#### 从镜像证明中提取包信息

要从镜像的 SLSA 来源证明中获取特定包的来源信息,您首先需要检索镜像的来源证明,然后筛选您感兴趣的特定包。

SLSA 来源证明包含一个 `materials` 数组,列出所有构建输入,包括包。您可以使用 `jq` 筛选此数组以查找特定包:

```console
$ docker scout attest get dhi.io/golang:1.26-alpine3.23 \
    --predicate-type https://slsa.dev/provenance/v0.2 | \
    jq '.predicate.materials[] | select( .uri == "https://dhi.io/apk/alpine/v3.23/main/aarch64/golang-1.26-1.26.0-r0.apk" )'
```

在 `select()` 筛选器中将包 URI 替换为您要查找的特定包。您可以通过首先运行不带 `select()` 筛选器的命令来查找可用包,以查看所有材料。

这返回包 URI 及其 SHA-256 摘要:

```json
{
  "uri": "https://dhi.io/apk/alpine/v3.23/main/aarch64/golang-1.26-1.26.0-r0.apk",
  "digest": {
    "sha256": "4082a2500abc2e7b8435f9398d3514d760044fa52ca3d10cf80015469124a838"
  }
}
```

#### 列出包的证明

使用上一节中的包摘要,您可以列出该包的所有可用证明:

```console
$ curl -s https://dhi.io/apk/alpine/v3.23/main/sha256:4082a2500abc2e7b8435f9398d3514d760044fa52ca3d10cf80015469124a838/attestations/list | jq .
```

这返回有关包及其可用证明的信息:

```json
{
  "subject": {
    "name": "pkg:apk/alpine/golang-1.26@1.26.0-r0?os_name=&os_version=",
    "digest": {
      "sha256": "4082a2500abc2e7b8435f9398d3514d760044fa52ca3d10cf80015469124a838"
    }
  },
  "attestations": [
    {
      "predicate_type": "https://slsa.dev/provenance/v1",
      "digest": {
        "sha256": "97c919cf0edb27087739bbabeea4c1ef88d069cd41791476ba64b69280d63a32"
      },
      "url": "https://dhi.io/apk/alpine/v3.23/main/sha256:4082a2500abc2e7b8435f9398d3514d760044fa52ca3d10cf80015469124a838/attestations/sha256:97c919cf0edb27087739bbabeea4c1ef88d069cd41791476ba64b69280d63a32"
    }
  ]
}
```

#### 检索包证明

要检索实际的证明内容,请使用证明列表中提供的 URL:

```console
$ curl -s https://dhi.io/apk/alpine/v3.23/main/sha256:4082a2500abc2e7b8435f9398d3514d760044fa52ca3d10cf80015469124a838/attestations/sha256:97c919cf0edb27087739bbabeea4c1ef88d069cd41791476ba64b69280d63a32 | jq .
```

这返回包的完整 SLSA 来源证明,其中包括有关包如何构建、其依赖项和其他构建材料的信息。

您可以递归地继续此过程,以追溯供应链一直到用于创建包的编译器和其他构建工具。
