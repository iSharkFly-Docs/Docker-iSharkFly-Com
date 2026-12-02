---
title: 使用 Docker 加固镜像
description: 了解如何在 Dockerfile、CI 流水线和标准开发工作流程中拉取、运行和引用 Docker 加固镜像。
---

# 使用 Docker 加固镜像

您可以像使用 Docker Hub 上的任何其他镜像一样使用 Docker 加固镜像 (DHI)。DHI 遵循相同的熟悉使用模式。使用 `docker pull` 拉取它们,在 Dockerfile 中引用它们,并使用 `docker run` 运行容器。

关键区别在于 DHI 注重安全性并有意保持最小化以减少攻击面。这意味着某些变体不包含 shell 或包管理器,并且默认情况下可能以非 root 用户身份运行。

> [!IMPORTANT]
>
> 您必须向 Docker 加固镜像注册表 (`dhi.io`) 进行身份验证才能拉取 DHI 社区版镜像。您可以使用以下任一方式进行身份验证:
>
> - **Docker ID 和密码:** 使用您的 Docker Hub 用户名和密码。如果您还没有 Docker 账户,可以免费[创建一个](/accounts/individual/create-account)。
> - **访问令牌:** 对于个人账户使用[个人访问令牌 (PAT)](/security/access-tokens/personal-access-tokens),或者使用[组织访问令牌 (OAT)](/security/access-tokens/organization-access-tokens),并将您的组织命名空间作为用户名。
> - OIDC: 在 GitHub Actions 中,使用来自与您的组织命名空间的 [OIDC 连接](/security/authentication/oidc-connections/create-manage)的 Docker 颁发的访问令牌作为用户名。
>
> 运行 `docker login dhi.io` 进行身份验证。

## 采用 DHI 时的注意事项

Docker 加固镜像有意保持最小化以提高安全性。如果您正在更新现有的 Dockerfile 或框架以使用 DHI,请记住运行时镜像不包含 shell 或包管理器,默认情况下以非 root 用户身份运行,并且可能具有与您熟悉的镜像不同的配置。

有关迁移注意事项的全面检查清单和详细指导,请参阅[迁移到 Docker 加固镜像](/dhi/migration/)。

## 拉取、运行和引用 DHI

Docker 加固镜像根据您的订阅使用不同的镜像引用:

| 订阅类型            | 镜像引用                     | 身份验证              |
|---------------------|-----------------------------|-----------------------|
| 社区版              | `dhi.io/<image>:<tag>`      | `docker login dhi.io` |
| 精选版和企业版      | `<your-org>/<image>:<tag>`  | `docker login`        |

精选版和企业版用户应该将存储库[镜像](/dhi/how-to/mirror)到他们的 Docker Hub 组织,以访问合规性变体和自定义功能。

身份验证后,在标准 Docker 命令和 Dockerfile 中使用镜像引用。例如:

```console
$ docker pull dhi.io/python:3.13
$ docker run --rm dhi.io/python:3.13 python -c "print('Hello from DHI')"
```

```dockerfile
FROM dhi.io/python:3.13
COPY . /app
CMD ["python", "/app/main.py"]
```

对于多阶段构建:
- 对于需要 shell 或包管理器的构建阶段使用 `-dev` 标签。请参阅[为基于框架的应用程序使用 dev 变体](#use-dev-variants-for-framework-based-applications)。
- 对于具有最小运行时依赖项的编译可执行文件使用 `static` 镜像。请参阅[为编译的可执行文件使用静态镜像](#use-a-static-image-for-compiled-executables)。

要了解如何搜索可用的变体,请参阅[搜索和评估镜像](/dhi/how-to/search-evaluate)。

## 在 CI/CD 流水线中使用 DHI

Docker 加固镜像在您的 CI/CD 流水线中的工作方式与任何其他镜像一样。您可以在 Dockerfile 中引用它们,将它们作为流水线步骤的一部分拉取,或者在构建和测试期间基于它们运行容器。

在 GitHub Actions 中,您的 Docker 组织可以使用 OIDC 连接,使用短期的 Docker 访问令牌进行身份验证,而不是存储组织访问令牌 (OAT)。对于 Docker Hub 上的镜像,授予对 `<your-organization-namespace>/<repository>` 的拉取访问权限。您的组织的 DHI 订阅仍然决定对付费镜像变体的访问。

有关读取镜像清单及其私有证明的示例,请参阅[在 GitHub Actions 中使用 OIDC 进行身份验证](#authenticate-with-oidc-in-github-actions)。

与典型的容器镜像不同,DHI 还包括已签名的[证明](/dhi/explore/security-concepts/attestations),例如 SBOM 和来源元数据。如果您的工具支持,您可以将这些纳入您的流水线以支持供应链安全、策略检查或审计要求。

为了加强您的软件供应链,请考虑在从 DHI 构建镜像时添加您自己的证明。这使您可以记录镜像的构建方式,验证其完整性,并使用 Docker Scout 等工具启用下游验证和策略执行。

要了解如何在构建过程中附加证明,请参阅 [Docker 构建证明](/build/metadata/attestations/)。

### 在 GitHub Actions 中使用 OIDC 进行身份验证

使用 [OIDC 连接](/security/authentication/oidc-connections/create-manage)通过短期的 Docker 访问令牌读取 DHI 镜像和证明。使用您的 Docker [组织命名空间](/accounts/organization/setup/#names-versus-namespaces)作为用户名,使用 Docker 颁发的访问令牌作为密码。GitHub 身份令牌被交换为此访问令牌。不要使用 GitHub 身份令牌作为注册表密码。

配置连接的[规则集和主题声明](/security/authentication/oidc-connections/rulesets-claims)以匹配您的工作流。存储库访问取决于您使用的注册表:

- 对于通过 `dhi.io` 提供的免费镜像及其证明,使用您的组织命名空间和 Docker 颁发的访问令牌进行身份验证。
- 对于 Docker Hub 上的镜像或自定义镜像,授予对 `<your-organization-namespace>/<repository>` 的拉取访问权限。
- 从 `registry.scout.docker.com` 直接读取需要访问引用的存储库,并在 Scout 注册表路径中使用您的 Docker 组织命名空间。

有关权限边界,请参阅 [DHI 和 Scout 兼容性例外](/security/authentication/oidc-connections/rulesets-claims#dhi-and-scout-compatibility-exceptions)。

存储库授权可以覆盖确切的存储库、命名空间中的所有存储库 (`namespace/*`) 或公共 Docker Hub 存储库 (`*/*/public`,仅限拉取访问)。公共访问适用于跨命名空间。它要求在每次读取授权时存储库必须是公共的。它不授予对私有存储库的访问权限,也不移除 DHI 订阅、FIPS 或扩展生命周期支持要求。

授权是累加的。推送访问包括拉取访问。确切的拉取授权不能限制匹配的命名空间范围的推送授权。要将存储库限制为仅拉取访问,请删除每个匹配的推送授权。`dhi.io` 端点接受使用 OIDC 凭据的读取操作。推送授权还授权支持的上传到 `registry.scout.docker.com`,但不授权删除。

有关示例规则集配置和授权组合,请参阅[规则集示例](/security/authentication/oidc-connections/rulesets-claims#ruleset-examples)。

存储库授权还控制从 `registry.scout.docker.com` 直接读取镜像的私有证明。您的组织的 DHI 订阅也决定对付费镜像变体的访问。管理自定义定义需要[自定义 DHI](/dhi/how-to/customize) 中描述的目标存储库权限。

以下工作流使用 `regctl` 读取镜像清单并列出其证明。设置这些 GitHub Actions 存储库变量:

- `DOCKER_ORG`: 您的 Docker 组织命名空间
- `DOCKER_OIDC_CONNECTION_ID`: 您的 OIDC 连接 ID
- `DHI_REPOSITORY`: 镜像的存储库名称,例如 `dhi-node`
- `DHI_TAG`: 镜像标签,例如 `22`

授予连接对 `DOCKER_ORG/DHI_REPOSITORY` 的拉取访问权限,并确保其主题声明与在您选定分支上运行的此工作流的 `workflow_dispatch` 匹配。交换请求一个五分钟生命周期的令牌。在令牌过期之前运行注册表操作。较长的作业必须在进一步的注册表操作之前获取新令牌。

```yaml
name: Read DHI attestations
on:
  workflow_dispatch:

permissions:
  contents: read
  id-token: write

jobs:
  verify:
    runs-on: ubuntu-latest
    env:
      DOCKER_ORG: ${{ vars.DOCKER_ORG }}
      DOCKER_OIDC_CONNECTION_ID: ${{ vars.DOCKER_OIDC_CONNECTION_ID }}
      DHI_REPOSITORY: ${{ vars.DHI_REPOSITORY }}
      DHI_TAG: ${{ vars.DHI_TAG }}
    steps:
      - name: Install regctl
        uses: regclient/actions/regctl-installer@v0.1.0
        with:
          release: v0.8.2
      - name: Exchange the GitHub identity token and sign in
        uses: actions/github-script@v8
        with:
          script: |
            const identityToken = await core.getIDToken('https://identity.docker.com');
            const response = await fetch('https://identity.docker.com/oauth/token', {
              method: 'POST',
              headers: {'Content-Type': 'application/x-www-form-urlencoded'},
              body: new URLSearchParams({
                grant_type: 'urn:ietf:params:oauth:grant-type:token-exchange',
                subject_token_type: 'urn:ietf:params:oauth:token-type:id_token',
                subject_token: identityToken,
                connection_id: process.env.DOCKER_OIDC_CONNECTION_ID,
                expires_in: '300'
              })
            });
            if (!response.ok) {
              throw new Error(`Docker token exchange failed: HTTP ${response.status}`);
            }
            const {access_token: token} = await response.json();
            if (typeof token !== 'string' || !token) {
              throw new Error('Docker token exchange returned no access token');
            }
            core.setSecret(token);
            for (const registry of ['docker.io', 'registry.scout.docker.com']) {
              await exec.getExecOutput('regctl', [
                'registry', 'login', registry,
                '--user', process.env.DOCKER_ORG, '--pass-stdin'
              ], {input: token, silent: true});
            }
      - name: Read the manifest and list attestations
        run: |
          regctl manifest get "docker.io/${DOCKER_ORG}/${DHI_REPOSITORY}:${DHI_TAG}"
          regctl artifact list "docker.io/${DOCKER_ORG}/${DHI_REPOSITORY}:${DHI_TAG}" \
            --external "registry.scout.docker.com/${DOCKER_ORG}/${DHI_REPOSITORY}" \
            --platform linux/amd64
      - name: Sign out
        if: always()
        run: |
          regctl registry logout docker.io
          regctl registry logout registry.scout.docker.com
```

对于通过 `dhi.io` 提供的免费镜像,登录到 `dhi.io` 并对两个命令都使用 `dhi.io/<image>:<tag>`。省略 `--external`,以便镜像和证明读取都使用 `dhi.io`。完成后退出 `dhi.io`。

### 使用 ORAS 发现证明

您可以使用 [ORAS](https://oras.land/) 来发现和检查附加到 Docker 加固镜像的证明。这在 CI/CD 流水线中特别有用,用于供应链安全验证和合规性检查。

对于自动化工作流,使用[组织访问令牌 (OAT)](/security/access-tokens/organization-access-tokens) 进行身份验证。OAT 由组织而不是个人用户拥有,因此更适合 CI/CD 流水线。

要使用 ORAS 发现证明:

1. [生成组织访问令牌](/security/access-tokens/organization-access-tokens),具有**读取公共存储库**范围。

   以下示例展示了如何在 `dhi.io` 的 DHI 社区版镜像上发现证明。如果您正在发现镜像到您的组织的镜像上的证明,请生成一个限定为从您的镜像存储库读取的 OAT,而不是**读取公共存储库**。

2. 使用您的组织命名空间作为用户名和 OAT 作为密码登录到 `dhi.io`。

   > [!WARNING]
   >
   > 以下示例出于演示目的直接在命令行上导出凭据。这会在您的 shell 历史记录和进程列表中暴露敏感令牌。在生产环境中,使用安全方法,例如从具有受限权限的文件读取、在运行时加载的环境文件或密钥管理工具。

    ```console
    $ oras login dhi.io -u <YOUR_ORGANIZATION_NAMESPACE>
    ```

   或者在 CI/CD 流水线中非交互式地设置您的组织命名空间和令牌:

   ```console
   $ export DOCKER_ORG="YOUR_ORGANIZATION_NAMESPACE"
   $ export OAT="YOUR_ORGANIZATION_ACCESS_TOKEN"
   $ echo $OAT | oras login dhi.io -u "$DOCKER_ORG" --password-stdin
   ```

3. 在 DHI 镜像上发现证明:

   ```console
   $ oras discover dhi.io/node:24-dev --platform linux/amd64
   ```

   > [!NOTE]
   >
   > `--platform` 标志是必需的。如果没有它,`oras discover` 会解析为多架构镜像索引,它只返回索引级别的签名,而不是每个平台证明的完整集合。

   成功的响应会列出附加到镜像的证明,包括 SBOM、来源、漏洞报告和变更日志元数据。

## 为编译的可执行文件使用静态镜像

Docker 加固镜像包括一个 `static` 镜像存储库,专门设计用于在极其最小和安全的运行时中运行编译的可执行文件。与非加固的 `FROM scratch` 镜像不同,DHI `static` 镜像包括证明和基本包,如 `ca-certificates`。

使用 `-dev` 或其他构建器镜像编译您的二进制文件,然后将输出复制到 `static` 镜像中:

```dockerfile
FROM dhi.io/golang:1.22-dev AS build
WORKDIR /app
COPY . .
RUN CGO_ENABLED=0 go build -o myapp

FROM dhi.io/static:20230311
COPY --from=build /app/myapp /myapp
ENTRYPOINT ["/myapp"]
```

有关更多多阶段构建模式,请参阅 [Go 迁移示例](/dhi/migration/examples/go)。

## 为基于框架的应用程序使用 dev 变体

如果您正在构建需要包管理器或构建工具的框架应用程序(例如 Python、Node.js 或 Go),请在开发或构建阶段使用 `-dev` 变体。这些变体包括基本实用程序,如 shell、编译器和包管理器,以支持本地迭代和 CI 工作流。

在您的内部开发循环或隔离的 CI 阶段中使用 `-dev` 镜像以最大化生产力。一旦您准备好为生产环境生成工件,切换到较小的运行时变体以减少攻击面和镜像大小。

有关使用 dev 变体的详细多阶段 Dockerfile 示例,请参阅迁移示例:
- [Go](/dhi/migration/examples/go)
- [Python](/dhi/migration/examples/python)
- [Node.js](/dhi/migration/examples/node)

## 使用 Socket Firewall 变体监控包安装

如果您希望在依赖项安装期间进行供应链保护,请在构建阶段使用 Socket Firewall 变体代替标准的 `-dev` 变体。这些变体预装了 [Socket](https://socket.dev/) 来监控包管理器活动并在恶意包到达您的镜像之前阻止它们。

有两个层级可用。对于 Socket Firewall Free 使用 `-sfw-dev`,或者对于 Socket Firewall Enterprise 使用 `-sfw-ent-dev`(需要来自 Socket 的 API 密钥)。无论您使用哪个构建阶段变体,运行时阶段都保持不变。

```dockerfile
FROM dhi.io/python:3.13-alpine3.23-sfw-dev AS build
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

FROM dhi.io/python:3.13-alpine3.23
COPY --from=build /app /app
CMD ["python", "app.py"]
```

有关 Socket Firewall 变体的更多信息,请参阅[可用镜像类型](/dhi/explore/available)。

## 使用合规性和 ELS 变体

> **订阅:** Docker 加固镜像精选版或企业版

通过 DHI 精选版或 DHI 企业版订阅,您可以访问额外的镜像变体:

- 合规性变体: 符合监管要求的启用 FIPS 和 STIG 就绪的镜像
- ELS(扩展生命周期支持)变体(需要附加组件): 对生命周期结束的镜像版本的安全补丁

要访问这些变体,请将存储库[镜像](/dhi/how-to/mirror)到您的 Docker Hub 组织。对于 ELS,在设置镜像时启用**镜像生命周期结束的镜像**。镜像后,像使用任何其他镜像标签一样使用合规性或 EOL 标签。

## 与 Kubernetes 一起使用

在将 Docker 加固镜像部署到 Kubernetes 时,该过程类似于使用任何其他容器镜像,但有一个关键区别:您必须配置镜像拉取密钥以向 DHI 注册表进行身份验证。无论您是直接从 `dhi.io` 拉取、从 Docker Hub 上的镜像拉取,还是从您自己的第三方注册表拉取,都适用此规则。

### 创建镜像拉取密钥

您可以使用访问令牌或 Docker Desktop 凭据创建镜像拉取密钥。

对于 `--docker-server` 值:
- 对于直接从 Docker 加固镜像拉取的社区版镜像使用 `dhi.io`
- 对于 Docker Hub 上的镜像存储库使用 `docker.io`
- 对于第三方注册表使用您的注册表主机名

#### 使用访问令牌

使用[个人访问令牌 (PAT)](/security/access-tokens/personal-access-tokens) 或[组织访问令牌 (OAT)](/security/access-tokens/organization-access-tokens) 创建密钥。确保令牌至少具有对存储库的只读访问权限。

```console
$ kubectl create -n <kubernetes namespace> secret docker-registry <secret name> --docker-server=<registry server> \
        --docker-username=<registry user> --docker-password=<access token> \
        --docker-email=<registry email>
```

#### 使用 Docker Desktop 凭据

如果您已经使用 Docker Desktop 进行了身份验证,则可以使用存储的凭据创建密钥。此方法适用于您已通过 Docker Desktop 进行身份验证的注册表(使用 `docker login <registry>`)。

```console
$ NS=<namespace>
$ kubectl create -n ${NS} secret docker-registry dhi-pull-secret \
    --docker-server=<registry server> \
    --docker-username=<registry user> \
    --docker-password="$(echo https://<registry server> | docker-credential-desktop get | jq -r .Secret)" \
    --docker-email=<registry email>
```

此方法从 Docker Desktop 的凭据存储中提取凭据,避免了为本地开发创建单独访问令牌的需要。

### 测试镜像拉取密钥

创建密钥后,通过部署一个在其 `imagePullSecrets` 配置中引用该密钥的测试 pod 来验证它是否有效。

创建一个测试 pod:

```console
kubectl apply --wait -f - <<EOF
apiVersion: v1
kind: Pod
metadata:
  name: dhi-test
  namespace: <kubernetes namespace>
spec:
  containers:
  - name: test
    image: bash:5
    command: [ "sh", "-c", "echo 'Hello from DHI in Kubernetes!'" ]
  imagePullSecrets:
  - name: <secret name>
EOF
```

检查 pod 状态以确保它成功完成:

```console
$ kubectl get -n <kubernetes namespace> pods/dhi-test
```

成功的测试显示 `Completed` 状态:

```console
NAME       READY   STATUS      RESTARTS     AGE
dhi-test   0/1     Completed   ...          ...
```

如果您看到 `ErrImagePull` 状态,则说明您的密钥配置存在问题:

```console
NAME       READY   STATUS         RESTARTS   AGE
dhi-test   0/1     ErrImagePull   0          ...
```

验证 pod 输出是否与预期消息匹配:

```console
$ kubectl logs -n <kubernetes namespace> pods/dhi-test
Hello from DHI in Kubernetes!
```

清理测试 pod:

```console
$ kubectl delete -n <kubernetes namespace> pods/dhi-test
```
