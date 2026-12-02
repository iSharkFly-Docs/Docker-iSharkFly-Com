---
title: 将服务部署到 Swarm
description: 将服务部署到 Swarm
outline:
  - 2
  - 4
---

# 将服务部署到 Swarm

Swarm 服务使用声明式模型，这意味着您定义服务的期望状态，并依赖 Docker 维护这个状态。该状态包括以下信息（但不限于）：

- 服务容器应运行的镜像名称和标签
- 有多少容器参与该服务
- 是否向 swarm 外部的客户端公开任何端口
- 当 Docker 启动时服务是否应该自动启动
- 重启服务时发生的特定行为（例如是否使用滚动重启）
- 服务可以运行的节点的特征（例如资源约束和放置偏好）

有关 Swarm 模式的概述，请参阅 [Swarm 模式关键概念](/engine/swarm/key-concepts)。
有关服务如何工作的概述，请参阅[服务如何工作](/engine/swarm/how-swarm-mode-works/services)。

## 创建服务

要创建一个没有额外配置的单副本服务，您只需提供镜像名称。此命令启动一个具有随机生成名称且没有发布端口的 Nginx 服务。这是一个简单的例子，因为您无法与 Nginx 服务交互。

```console
$ docker service create nginx
```

服务被调度到可用节点上。要确认服务已成功创建并启动，请使用 `docker service ls` 命令：

```console
$ docker service ls

ID                  NAME                MODE                REPLICAS            IMAGE                                                                                             PORTS
a3iixnklxuem        quizzical_lamarr    replicated          1/1                 docker.io/library/nginx@sha256:41ad9967ea448d7c2b203c699b429abe1ed5af331cd92533900c6d77490e0268
```

创建的服务并不总是立即运行。如果其镜像不可用、如果没有节点满足您为服务配置的要求或其他原因，服务可能处于挂起状态。请参阅[挂起的服务](/engine/swarm/how-swarm-mode-works/services#pending-services)以获取更多信息。

要为您的服务提供名称，请使用 `--name` 标志：

```console
$ docker service create --name my_web nginx
```

就像独立容器一样，您可以通过在镜像名称之后添加命令来指定服务的容器应运行的命令。此示例启动一个名为 `helloworld` 的服务，该服务使用 `alpine` 镜像并运行命令 `ping docker.com`：

```console
$ docker service create --name helloworld alpine ping docker.com
```

您还可以为服务指定要使用的镜像标签。此示例修改上一个示例以使用 `alpine:3.6` 标签：

```console
$ docker service create --name helloworld alpine:3.6 ping docker.com
```

有关镜像标签解析的更多详细信息，请参阅[指定服务应使用的镜像版本](#specify-the-image-version-a-service-should-use)。

### Swarm 的 gMSA

> [!NOTE]
>
> 此示例仅适用于 Windows 容器。

Swarm 现在允许使用 Docker 配置作为 gMSA 凭据规范 - 这是 Active Directory 验证应用程序的要求。这减轻了将凭据规范分发到使用它们的节点的负担。

以下示例假设 gMSA 及其凭据规范（称为 credspec.json）已经存在，并且部署到的节点已正确配置用于 gMSA。

要将配置用作凭据规范，首先创建包含凭据规范的 Docker 配置：

```console
$ docker config create credspec credspec.json
```

现在，您应该有一个名为 credspec 的 Docker 配置，您可以使用此凭据规范创建服务。为此，使用 --credential-spec 标志和配置名称，如下所示：

```console
$ docker service create --credential-spec="config://credspec" <your image>
```

您的服务在启动时使用 gMSA 凭据规范，但与典型的 Docker 配置（通过传递 --config 标志使用）不同，凭据规范不会挂载到容器中。

### 使用私有仓库上的镜像创建服务

如果您的镜像在需要登录的私有仓库上可用，请在登录后使用 `--with-registry-auth` 标志与 `docker service create` 一起使用。如果您的镜像存储在 `registry.example.com`（这是一个私有仓库）上，请使用如下命令：

```console
$ docker login registry.example.com

$ docker service  create \
  --with-registry-auth \
  --name my_service \
  registry.example.com/acme/my_image:latest
```

这会使用加密的 WAL 日志将登录令牌从本地客户端传递到部署服务的 swarm 节点。有了这些信息，节点能够登录仓库并拉取镜像。

### 为托管服务账户提供凭据规范

在 Enterprise Edition 3.0 中，通过使用 Docker 配置功能集中分发和管理组托管服务账户（gMSA）凭据来提高安全性。Swarm 现在允许使用 Docker 配置作为 gMSA 凭据规范，这减轻了将凭据规范分发到使用它们的节点的负担。

> [!NOTE]
>
> 此选项仅适用于使用 Windows 容器的服务。

凭据规范文件在运行时应用，消除了对基于主机的凭据规范文件或注册表项的需要 - 不会将 gMSA 凭据写入工作节点的磁盘。您可以在容器启动之前使运行 swarm kit 工作节点的 Docker Engine 使用凭据规范。在使用基于 gMSA 的配置部署服务时，凭据规范会直接传递给该服务中容器的运行时。

`--credential-spec` 必须采用以下格式之一：

- `file://<filename>`：引用的文件必须存在于 Docker 数据目录的 `CredentialSpecs` 子目录中，在 Windows 上默认为 `C:\ProgramData\Docker\`。例如，指定 `file://spec.json` 加载 `C:\ProgramData\Docker\CredentialSpecs\spec.json`。
- `registry://<value-name>`：从守护进程主机上的 Windows 注册表读取凭据规范。
- `config://<config-name>`：配置名称在 CLI 中自动转换为配置 ID。使用指定 `config` 中包含的凭据规范。

以下简单示例从您的 Active Directory (AD) 实例检索 gMSA 名称和 JSON 内容：

```console
$ name="mygmsa"
$ contents="{...}"
$ echo $contents > contents.json
```

确保您要部署到的节点已正确配置用于 gMSA。

要将配置用作凭据规范，请在名为 `credpspec.json` 的凭据规范文件中创建 Docker 配置。
您可以为 `config` 的名称指定任何名称。

```console
$ docker config create --label com.docker.gmsa.name=mygmsa credspec credspec.json
```

现在您可以使用此凭据规范创建服务。使用配置名称指定 `--credential-spec` 标志：

```console
$ docker service create --credential-spec="config://credspec" <your image>
```

您的服务在启动时使用 gMSA 凭据规范，但与典型的 Docker 配置（通过传递 --config 标志使用）不同，凭据规范不会挂载到容器中。

## 更新服务

您可以使用 `docker service update` 命令更改现有服务的几乎所有内容。当您更新服务时，Docker 停止其容器并使用新配置重新启动它们。

由于 Nginx 是一个 Web 服务，如果您将端口 80 发布到 swarm 外部的客户端，它会工作得更好。您可以在创建服务时使用 `-p` 或 `--publish` 标志指定此项。更新现有服务时，该标志是 `--publish-add`。还有一个 `--publish-rm` 标志用于删除先前发布的端口。

假设上一节中的 `my_web` 服务仍然存在，使用以下命令将其更新为发布端口 80。

```console
$ docker service update --publish-add 80 my_web
```

要验证它是否工作，请使用 `docker service ls`：

```console
$ docker service ls

ID                  NAME                MODE                REPLICAS            IMAGE                                                                                             PORTS
4nhxl7oxw5vz        my_web              replicated          1/1                 docker.io/library/nginx@sha256:41ad9967ea448d7c2b203c699b429abe1ed5af331cd92533900c6d77490e0268   *:0->80/tcp
```

有关发布端口如何工作的更多信息，请参阅[发布端口](#publish-ports)。

您可以更新现有服务的几乎每个配置细节，包括它运行的镜像名称和标签。请参阅[在创建后更新服务的镜像](#update-a-services-image-after-creation)。

## 删除服务

要删除服务，请使用 `docker service remove` 命令。您可以通过其 ID 或名称删除服务，如 `docker service ls` 命令的输出所示。以下命令删除 `my_web` 服务。

```console
$ docker service remove my_web
```

## 服务配置详细信息

以下部分提供有关服务配置的详细信息。本主题并未涵盖每个标志或场景。在几乎每个可以在服务创建时定义配置的实例中，您也可以以类似的方式更新现有服务的配置。

请参阅 [`docker service create`](/reference/cli/docker/service/create) 和 [`docker service update`](/reference/cli/docker/service/update) 的命令行参考，或使用 `--help` 标志运行其中一个命令。

### 配置运行时环境

您可以为容器中的运行时环境配置以下选项：

* 使用 `--env` 标志配置环境变量
* 使用 `--workdir` 标志配置容器内的工作目录
* 使用 `--user` 标志配置用户名或 UID

以下服务的容器有一个环境变量 `$MYVAR` 设置为 `myvalue`，从 `/tmp/` 目录运行，并以 `my_user` 用户身份运行。

```console
$ docker service create --name helloworld \
  --env MYVAR=myvalue \
  --workdir /tmp \
  --user my_user \
  alpine ping docker.com
```

### 更新现有服务运行的命令

要更新现有服务运行的命令，可以使用 `--args` 标志。以下示例更新名为 `helloworld` 的现有服务，使其运行命令 `ping docker.com` 而不是之前运行的任何命令：

```console
$ docker service update --args "ping docker.com" helloworld
```

### 指定服务应使用的镜像版本

在创建服务时不指定有关要使用的镜像版本的任何详细信息时，服务使用标记为 `latest` 标签的版本。您可以通过几种不同的方式强制服务使用镜像的特定版本，具体取决于您期望的结果。

镜像版本可以用几种不同的方式表达：

- 如果您指定标签，管理器（或 Docker 客户端，如果您使用[内容信任](/engine/security/trust/)）将该标签解析为摘要。当工作节点收到创建容器任务的请求时，工作节点只看到摘要，而不是标签。

  ```console
  $ docker service create --name="myservice" ubuntu:16.04
  ```

  一些标签表示离散版本，例如 `ubuntu:16.04`。这样的标签几乎总是随着时间的推移解析为稳定的摘要。建议您在可能的情况下使用这种标签。

  其他类型的标签，例如 `latest` 或 `nightly`，可能会经常解析为新的摘要，具体取决于镜像作者更新标签的频率。不建议使用经常更新的标签来运行服务，以防止不同的服务副本任务使用不同的镜像版本。

- 如果您根本不指定版本，按照惯例，镜像的 `latest` 标签会解析为摘要。工作节点在创建服务任务时使用此摘要的镜像。

  因此，以下两个命令是等效的：

  ```console
  $ docker service create --name="myservice" ubuntu

  $ docker service create --name="myservice" ubuntu:latest
  ```

- 如果您直接指定摘要，则在创建服务任务时始终使用该镜像的确切版本。

  ```console
  $ docker service create \
      --name="myservice" \
      ubuntu:16.04@sha256:35bc48a1ca97c3971611dc4662d08d131869daa692acb281c7e9e052924e38b1
  ```

当您创建服务时，镜像的标签会解析为**在服务创建时**标签指向的特定摘要。该服务的工作节点永远使用该特定摘要，除非显式更新服务。如果您确实使用经常更改的标签（例如 `latest`），此功能尤其重要，因为它确保所有服务任务使用相同版本的镜像。

> [!NOTE]>
>
> 如果启用了[内容信任](/engine/security/trust/)，客户端实际上在联系 swarm 管理器之前将镜像的标签解析为摘要，以验证镜像已签名。
> 因此，如果您使用内容信任，swarm 管理器会收到预解析的请求。在这种情况下，如果客户端无法将镜像解析为摘要，则请求失败。

如果管理器无法将标签解析为摘要，每个工作节点负责将标签解析为摘要，不同的节点可能使用不同版本的镜像。如果发生这种情况，会记录如下警告，将占位符替换为真实信息。

```text
unable to pin image <IMAGE-NAME> to digest: <REASON>
```

要查看镜像的当前摘要，请执行命令 `docker inspect <IMAGE>:<TAG>` 并查找 `RepoDigests` 行。以下是在撰写此内容时 `ubuntu:latest` 的当前摘要。为了清楚起见，输出已被截断。

```console
$ docker inspect ubuntu:latest
```

```json
"RepoDigests": [
    "ubuntu@sha256:35bc48a1ca97c3971611dc4662d08d131869daa692acb281c7e9e052924e38b1"
],
```

创建服务后，除非您使用 `--image` 标志显式运行 `docker service update`，否则其镜像永远不会更新，如下所述。其他更新操作（例如扩展服务、添加或删除网络或卷、重命名服务或任何其他类型的更新操作）不会更新服务的镜像。

### 在创建后更新服务的镜像

每个标签表示一个摘要，类似于 Git 哈希。一些标签，例如 `latest`，经常更新以指向新的摘要。其他标签，例如 `ubuntu:16.04`，表示一个已发布的软件版本，预计不会经常更新以指向新的摘要（如果有的话）。当您创建服务时，它被约束为使用镜像的特定摘要创建任务，直到您使用带有 `--image` 标志的 `service update` 更新服务。

当您使用 `--image` 标志运行 `service update` 时，swarm 管理器查询 Docker Hub 或您的私有 Docker 仓库以获取标签当前指向的摘要，并更新服务任务以使用该摘要。

> [!NOTE]
>
> 如果您使用[内容信任](/engine/security/trust/)，Docker 客户端会解析镜像，swarm 管理器会收到镜像和摘要，而不是标签。

通常，管理器可以将标签解析为新的摘要并更新服务，重新部署每个任务以使用新镜像。如果管理器无法解析标签或发生其他问题，接下来的两个部分概述了预期的情况。

#### 如果管理器解析标签

如果 swarm 管理器可以将镜像标签解析为摘要，它会指示工作节点重新部署任务并使用该摘要的镜像。

- 如果工作节点缓存了该摘要的镜像，它会使用它。

- 如果没有，它会尝试从 Docker Hub 或私有仓库拉取镜像。

  - 如果成功，任务将使用新镜像部署。

  - 如果工作节点无法拉取镜像，服务将无法在该工作节点上部署。Docker 会尝试再次部署任务，可能在不同的工作节点上。

#### 如果管理器无法解析标签

如果 swarm 管理器无法将镜像解析为摘要，并非一切都失去了：

- 管理器指示工作节点使用该标签的镜像重新部署任务。

- 如果工作节点有解析为该标签的本地缓存镜像，它会使用该镜像。

- 如果工作节点没有解析为该标签的本地缓存镜像，工作节点会尝试连接到 Docker Hub 或私有仓库以在该标签处拉取镜像。

  - 如果成功，工作节点使用该镜像。

  - 如果失败，任务将无法部署，管理器会尝试再次部署任务，可能在不同的工作节点上。

### 发布端口

创建 swarm 服务时，您可以通过两种方式将该服务的端口发布到 swarm 外部的主机：

- [您可以依赖路由网格](#publish-a-services-ports-using-the-routing-mesh)。当您发布服务端口时，swarm 使服务在每个节点的目标端口上可访问，无论该节点上是否有该服务的任务正在运行。这不太复杂，是许多类型服务的正确选择。

- [您可以直接在运行服务的 swarm 节点上发布服务任务的端口](#publish-a-services-ports-directly-on-the-swarm-node)。这绕过了路由网格并提供最大的灵活性，包括您开发自己的路由框架的能力。但是，您负责跟踪每个任务在哪里运行并将请求路由到任务，以及在节点之间进行负载平衡。

继续阅读以了解有关这些方法中每一种的更多信息和用例。

#### 使用路由网格发布服务的端口

要在 swarm 外部发布服务的端口，请使用 `--publish <PUBLISHED-PORT>:<SERVICE-PORT>` 标志。swarm 使服务在每个 swarm 节点的已发布端口上可访问。如果外部主机连接到任何 swarm 节点上的该端口，路由网格会将其路由到任务。外部主机不需要知道服务任务的 IP 地址或内部使用的端口即可与服务交互。当用户或进程连接到服务时，任何运行服务任务的工作节点都可能响应。有关 swarm 服务网络的更多详细信息，请参阅[管理 swarm 服务网络](/engine/swarm/networking)。

##### 示例：在 10 节点 swarm 上运行三任务 Nginx 服务

假设您有一个 10 节点的 swarm，并且在 10 节点 swarm 上部署了一个运行三个任务的 Nginx 服务：

```console
$ docker service create --name my_web \
                        --replicas 3 \
                        --publish published=8080,target=80 \
                        nginx
```

三个任务在最多三个节点上运行。您不需要知道哪些节点正在运行任务；连接到 10 个节点中的任何一个的端口 8080 都会将您连接到三个 `nginx` 任务之一。您可以使用 `curl` 测试这一点。以下示例假设 `localhost` 是 swarm 节点之一。如果情况并非如此，或者 `localhost` 未解析为主机上的 IP 地址，请替换主机的 IP 地址或可解析的主机名。

HTML 输出已被截断：

```console
$ curl localhost:8080

<!DOCTYPE html>
<html>
<head>
<title>Welcome to nginx!</title>
...truncated...
</html>
```

后续连接可能会路由到同一个 swarm 节点或不同的节点。

#### 直接在 swarm 节点上发布服务的端口

如果您需要根据应用程序状态做出路由决策或需要完全控制将请求路由到服务任务的过程，则使用路由网格可能不是您的应用程序的正确选择。要直接在运行它的节点上发布服务的端口，请使用 `--publish` 标志的 `mode=host` 选项。

> [!NOTE]
>
> 如果您使用 `mode=host` 直接在 swarm 节点上发布服务的端口，并且还设置了 `published=<PORT>`，这会创建一个隐式限制，即您只能在给定的 swarm 节点上为该服务运行一个任务。您可以通过指定 `published` 而不带端口定义来解决此问题，这会导致 Docker 为每个任务分配一个随机端口。
>
> 此外，如果您使用 `mode=host` 并且不在 `docker service create` 上使用 `--mode=global` 标志，则很难知道哪些节点正在运行服务以将工作路由到它们。

##### 示例：在每个 swarm 节点上运行 `nginx` Web 服务器服务

[nginx](https://hub.docker.com/_/nginx/) 是一个开源反向代理、负载平衡器、HTTP 缓存和 Web 服务器。如果您使用路由网格将 nginx 作为服务运行，连接到任何 swarm 节点上的 nginx 端口会显示（实际上）运行服务的随机 swarm 节点的网页。

以下示例在 swarm 中的每个节点上将 nginx 作为服务运行，并在每个 swarm 节点上本地公开 nginx 端口。

```console
$ docker service create \
  --mode global \
  --publish mode=host,target=80,published=8080 \
  --name=nginx \
  nginx:latest
```

您可以在每个 swarm 节点的端口 8080 上访问 nginx 服务器。如果您向 swarm 添加节点，则会在其上启动 nginx 任务。您不能在绑定到端口 8080 的任何 swarm 节点上启动另一个服务或容器。

> [!NOTE]
>
> 这是一个纯粹的说明性示例。为多层服务创建应用层路由框架是复杂的，超出了本主题的范围。

### 将服务连接到覆盖网络

您可以使用覆盖网络连接 swarm 内的一个或多个服务。

首先，在管理器节点上使用带有 `--driver overlay` 标志的 `docker network create` 命令创建覆盖网络。

```console
$ docker network create --driver overlay my-network
```

在 swarm 模式下创建覆盖网络后，所有管理器节点都可以访问该网络。

您可以创建新服务并传递 `--network` 标志以将服务附加到覆盖网络：

```console
$ docker service create \
  --replicas 3 \
  --network my-network \
  --name my-web \
  nginx
```

swarm 将 `my-network` 扩展到运行服务的每个节点。

您还可以使用 `--network-add` 标志将现有服务连接到覆盖网络。

```console
$ docker service update --network-add my-network my-web
```

要断开正在运行的服务与网络的连接，请使用 `--network-rm` 标志。

```console
$ docker service update --network-rm my-network my-web
```

有关覆盖网络和服务发现的更多信息，请参阅[将服务附加到覆盖网络](/engine/swarm/networking)和 [Docker swarm 模式覆盖网络安全模型](/engine/network/drivers/overlay)。

### 授予服务访问密钥的权限

要创建具有访问 Docker 管理的密钥权限的服务，请使用 `--secret` 标志。有关更多信息，请参阅[管理 Docker 服务的敏感字符串（密钥）](/engine/swarm/secrets)

### 自定义服务的隔离模式

> [!IMPORTANT]
>
> 此设置仅适用于 Windows 主机，Linux 主机会忽略它。

Docker 允许您指定 swarm 服务的隔离模式。隔离模式可以是以下之一：

- `default`：使用为 Docker 主机配置的默认隔离模式，如 `daemon.json` 中的 `-exec-opt` 标志或 `exec-opts` 数组配置的那样。如果守护进程未指定隔离技术，`process` 是 Windows Server 的默认值，`hyperv` 是 Windows 10 的默认值（也是唯一的选择）。

- `process`：将服务任务作为主机上的单独进程运行。

  > [!NOTE]
  >
  > `process` 隔离模式仅在 Windows Server 上受支持。
  > Windows 10 仅支持 `hyperv` 隔离模式。

- `hyperv`：将服务任务作为隔离的 `hyperv` 任务运行。这会增加开销，但提供更多隔离。

您可以在创建或更新新服务时使用 `--isolation` 标志指定隔离模式。

### 控制服务放置

Swarm 服务提供了几种不同的方式来控制服务在不同节点上的规模和放置。

- 您可以指定服务是否需要运行特定数量的副本或应该在每个工作节点上全局运行。请参阅[副本或全局服务](#replicated-or-global-services)。

- 您可以配置服务的 [CPU 或内存要求](#reserve-memory-or-cpus-for-a-service)，服务只在能够满足这些要求的节点上运行。

- [放置约束](#placement-constraints)让您配置服务仅在具有特定（任意）元数据集的节点上运行，如果不存在适当的节点，则会导致部署失败。例如，您可以指定您的服务应仅在任意标签 `pci_compliant` 设置为 `true` 的节点上运行。

- [放置偏好](#placement-preferences)让您对每个节点应用具有一系列值的任意标签，并使用算法在这些节点之间分布服务的任务。目前，唯一支持的算法是 `spread`，它试图均匀地放置它们。例如，如果您为每个节点标记一个标签 `rack`，其值为 1-10，然后指定一个基于 `rack` 的放置偏好，那么服务任务会尽可能均匀地放置在所有具有标签 `rack` 的节点上（按值），在考虑其他放置约束、放置偏好和其他特定于节点的限制之后。

  与约束不同，放置偏好是尽力而为的，如果没有节点能够满足偏好，服务不会部署失败。如果您为服务指定放置偏好，则在 swarm 管理器决定哪些节点应运行服务任务时，匹配该偏好的节点排名更高。其他因素，例如服务的高可用性，也会影响哪些节点被调度来运行服务任务。例如，如果您有 N 个节点具有 rack 标签（然后还有一些其他节点），并且您的服务配置为运行 N+1 个副本，则 +1 会被调度到尚未在其上运行服务的节点上（如果有的话），无论该节点是否具有 `rack` 标签。


#### 副本或全局服务

Swarm 模式有两种类型的服务：副本和全局。对于副本服务，您指定 swarm 管理器要调度到可用节点上的副本任务数。对于全局服务，调度器在满足服务的[放置约束](#placement-constraints)和[资源要求](#reserve-memory-or-cpus-for-a-service)的每个可用节点上放置一个任务。

您使用 `--mode` 标志控制服务类型。如果您不指定模式，则服务默认为 `replicated`。对于副本服务，您使用 `--replicas` 标志指定要启动的副本任务数。例如，要启动具有 3 个副本任务的副本 nginx 服务：

```console
$ docker service create \
  --name my_web \
  --replicas 3 \
  nginx
```

要在每个可用节点上启动全局服务，请将 `--mode global` 传递给 `docker service create`。每次新节点可用时，调度器都会在新节点上为全局服务放置一个任务。例如，要启动在 swarm 中每个节点上运行 alpine 的服务：

```console
$ docker service create \
  --name myservice \
  --mode global \
  alpine top
```

服务约束让您设置调度器将服务部署到节点之前节点必须满足的条件。您可以根据节点属性和元数据或引擎元数据对服务应用约束。有关约束的更多信息，请参阅 `docker service create` [CLI 参考](/reference/cli/docker/service/create)。

#### 为服务保留内存或 CPU

要为服务保留给定数量的内存或 CPU 数，请使用 `--reserve-memory` 或 `--reserve-cpu` 标志。如果没有可用节点能够满足要求（例如，如果您请求 4 个 CPU 而 swarm 中没有节点有 4 个 CPU），则服务保持挂起状态，直到有适当的节点可用来运行其任务。

##### 内存不足异常 (OOME)

如果您的服务尝试使用的内存超过 swarm 节点可用的内存，您可能会遇到内存不足异常 (OOME)，并且容器或 Docker 守护进程可能会被内核 OOM 杀手杀死。为了防止这种情况发生，请确保您的应用程序在具有足够内存的主机上运行，并参阅[了解内存不足的风险](/engine/containers/resource_constraints#understand-the-risks-of-running-out-of-memory)。

Swarm 服务允许您使用资源约束、放置偏好和标签来确保您的服务部署到适当的 swarm 节点。

#### 放置约束

使用放置约束来控制服务可以分配到的节点。在以下示例中，服务仅在[标签](/engine/swarm/manage-nodes#add-or-remove-label-metadata) `region` 设置为 `east` 的节点上运行。如果没有适当标记的节点可用，任务将在 `Pending` 中等待，直到它们可用。`--constraint` 标志使用相等运算符（`==` 或 `!=`）。对于副本服务，所有服务可能都在同一节点上运行，或者每个节点只运行一个副本，或者某些节点不运行任何副本。对于全局服务，服务在满足放置约束和任何[资源要求](#reserve-memory-or-cpus-for-a-service)的每个节点上运行。

```console
$ docker service create \
  --name my-nginx \
  --replicas 5 \
  --constraint node.labels.region==east \
  nginx
```

您还可以在 `compose.yaml` 文件中使用 `constraint` 服务级别键。

如果您指定多个放置约束，服务仅部署到满足所有约束的节点上。以下示例将服务限制为在所有 `region` 设置为 `east` 且 `type` 未设置为 `devel` 的节点上运行：

```console
$ docker service create \
  --name my-nginx \
  --mode global \
  --constraint node.labels.region==east \
  --constraint node.labels.type!=devel \
  nginx
```

您还可以将放置约束与放置偏好和 CPU/内存约束结合使用。请注意不要使用无法满足的设置。

有关约束的更多信息,请参阅 `docker service create` [CLI 参考](/reference/cli/docker/service/create)。

#### 放置偏好

虽然[放置约束](#placement-constraints)限制了服务可以运行的节点，但_放置偏好_会尝试以算法方式（目前只有均匀分布）将任务放置在适当的节点上。例如，如果您为每个节点分配一个 `rack` 标签，您可以设置放置偏好以按值在具有 `rack` 标签的节点之间均匀分布服务。这样，如果您失去一个机架，服务仍然在其他机架上的节点上运行。

放置偏好不是严格执行的。如果没有节点具有您在偏好中指定的标签，则服务会被部署，就好像没有设置偏好一样。

> [!NOTE]
>
> 全局服务会忽略放置偏好。

以下示例设置一个偏好，以根据 `datacenter` 标签的值在节点之间分布部署。如果某些节点有 `datacenter=us-east`，而其他节点有 `datacenter=us-west`，则服务会尽可能均匀地部署在两组节点上。

```console
$ docker service create \
  --replicas 9 \
  --name redis_2 \
  --placement-pref 'spread=node.labels.datacenter' \
  redis:7.4.0
```

> [!NOTE]
>
> 缺少用于分布的标签的节点仍然接收任务分配。作为一个组，这些节点接收的任务与由特定标签值标识的任何其他组的比例相等。从某种意义上说，缺失的标签与附加了值为 null 的标签相同。如果服务应该只在具有用于分布偏好的标签的节点上运行，则偏好应该与约束结合使用。

您可以指定多个放置偏好，它们按遇到的顺序处理。以下示例设置了一个具有多个放置偏好的服务。任务首先分布在各个数据中心，然后分布在机架上（由相应的标签指示）：

```console
$ docker service create \
  --replicas 9 \
  --name redis_2 \
  --placement-pref 'spread=node.labels.datacenter' \
  --placement-pref 'spread=node.labels.rack' \
  redis:7.4.0
```

您还可以将放置偏好与放置约束或 CPU/内存约束结合使用。请注意不要使用无法满足的设置。

此图说明了放置偏好如何工作：

![How placement preferences work](/assets/engine/swarm/images/placement_prefs.png)

使用 `docker service update` 更新服务时，`--placement-pref-add` 在所有现有放置偏好之后追加一个新的放置偏好。`--placement-pref-rm` 删除与参数匹配的现有放置偏好。


### 配置服务的更新行为

创建服务时，您可以指定当您运行 `docker service update` 时 swarm 应如何对服务应用更改的滚动更新行为。您还可以将这些标志作为更新的一部分指定为 `docker service update` 的参数。

`--update-delay` 标志配置服务任务或任务集之间更新的时间延迟。您可以将时间 `T` 描述为秒数 `Ts`、分钟数 `Tm` 或小时数 `Th` 的组合。因此 `10m30s` 表示 10 分 30 秒的延迟。

默认情况下，调度器一次更新 1 个任务。您可以传递 `--update-parallelism` 标志来配置调度器同时更新的服务任务的最大数量。

当单个任务的更新返回 `RUNNING` 状态时，调度器继续更新下一个任务，直到更新所有任务。如果在更新期间的任何时候任务返回 `FAILED`，调度器会暂停更新。您可以使用 `docker service create` 或 `docker service update` 的 `--update-failure-action` 标志控制行为。

在下面的示例服务中，调度器一次最多对 2 个副本应用更新。当更新的任务返回 `RUNNING` 或 `FAILED` 时，调度器在停止下一个要更新的任务之前等待 10 秒：

```console
$ docker service create \
  --replicas 10 \
  --name my_web \
  --update-delay 10s \
  --update-parallelism 2 \
  --update-failure-action continue \
  alpine
```

`--update-max-failure-ratio` 标志控制在更新期间可以失败的任务的比例，之后整个更新被视为失败。例如，使用 `--update-max-failure-ratio 0.1 --update-failure-action pause`，在更新的任务中有 10% 失败后，更新会暂停。

如果任务没有启动，或者在使用 `--update-monitor` 标志指定的监控期内停止运行，则认为单个任务更新失败。`--update-monitor` 的默认值为 30 秒，这意味着任务在启动后的前 30 秒内失败会计入服务更新失败阈值，之后的失败不计入。

### 回滚到服务的先前版本

如果服务的更新版本不能按预期运行，可以使用 `docker service update` 的 `--rollback` 标志手动回滚到服务的先前版本。这会将服务恢复到最近一次 `docker service update` 命令之前的配置。

其他选项可以与 `--rollback` 组合使用；例如，`--update-delay 0s`，以在任务之间没有延迟的情况下执行回滚：

```console
$ docker service update \
  --rollback \
  --update-delay 0s
  my_web
```

您可以配置服务以在服务更新部署失败时自动回滚。请参阅[如果更新失败则自动回滚](#automatically-roll-back-if-an-update-fails)。

手动回滚在服务器端处理，这允许手动启动的回滚遵守新的回滚参数。请注意，`--rollback` 不能与 `docker service update` 的其他标志一起使用。

### 如果更新失败则自动回滚

您可以以这样的方式配置服务：如果对服务的更新导致重新部署失败，服务可以自动回滚到先前的配置。这有助于保护服务可用性。您可以在服务创建或更新时设置以下一个或多个标志。如果您不设置值，则使用默认值。

| 标志                           | 默认值    | 描述                                                                                                                                                                                                                                                                                                             |
|:-------------------------------|:--------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `--rollback-delay`             | `0s`    | 回滚任务后在回滚下一个任务之前等待的时间量。值为 `0` 意味着在第一个回滚的任务部署后立即回滚第二个任务。                                                                                                                              |
| `--rollback-failure-action`    | `pause` | 当任务回滚失败时，是 `pause` 还是 `continue` 尝试回滚其他任务。                                                                                                                                                                                                                                       |
| `--rollback-max-failure-ratio` | `0`     | 回滚期间可容忍的失败率，指定为 0 到 1 之间的浮点数。例如，给定 5 个任务，失败率为 `.2` 将容忍一个任务回滚失败。值为 `0` 意味着不容忍任何失败，而值为 `1` 意味着容忍任意数量的失败。 |
| `--rollback-monitor`           | `5s`    | 每个任务回滚后监控失败的持续时间。如果任务在此时间段过去之前停止，则认为回滚失败。                                                                                                                                                                                               |
| `--rollback-parallelism`       | `1`     | 并行回滚的最大任务数。默认情况下，一次回滚一个任务。值为 `0` 会导致所有任务并行回滚。                                                                                                                                                     |

以下示例配置一个 `redis` 服务，以在 `docker service update` 部署失败时自动回滚。两个任务可以并行回滚。任务在回滚后被监控 20 秒以确保它们不会退出，并且容忍最大 20% 的失败率。`--rollback-delay` 和 `--rollback-failure-action` 使用默认值。

```console
$ docker service create --name=my_redis \
                        --replicas=5 \
                        --rollback-parallelism=2 \
                        --rollback-monitor=20s \
                        --rollback-max-failure-ratio=.2 \
                        redis:latest
```

### 授予服务访问卷或绑定挂载的权限

为了获得最佳性能和可移植性，您应该避免将重要数据直接写入容器的可写层。您应该改用数据卷或绑定挂载。这个原则也适用于服务。

您可以为 swarm 中的服务创建两种类型的挂载，`volume` 挂载或 `bind` 挂载。无论您使用哪种类型的挂载，都使用 `--mount` 标志在创建服务时配置它，或者在更新现有服务时使用 `--mount-add` 或 `--mount-rm` 标志。如果您不指定类型，则默认为数据卷。

#### 数据卷

数据卷是独立于容器存在的存储。swarm 服务下数据卷的生命周期与容器下的生命周期类似。卷的生命周期长于任务和服务，因此必须单独管理其删除。可以在部署服务之前创建卷，或者如果当任务被调度到特定主机时它们不存在于该主机上，它们会根据服务上的卷规范自动创建。

要将现有数据卷与服务一起使用，请使用 `--mount` 标志：

```console
$ docker service create \
  --mount src=<VOLUME-NAME>,dst=<CONTAINER-PATH> \
  --name myservice \
  <IMAGE>
```

如果当任务被调度到特定主机时名为 `<VOLUME-NAME>` 的卷不存在，则会创建一个。默认卷驱动程序是 `local`。要在此按需创建模式中使用不同的卷驱动程序，请使用 `--mount` 标志指定驱动程序及其选项：

```console
$ docker service create \
  --mount type=volume,src=<VOLUME-NAME>,dst=<CONTAINER-PATH>,volume-driver=<DRIVER>,volume-opt=<KEY0>=<VALUE0>,volume-opt=<KEY1>=<VALUE1>
  --name myservice \
  <IMAGE>
```

有关如何创建数据卷和使用卷驱动程序的更多信息，请参阅[使用卷](/engine/storage/volumes)。


#### 绑定挂载

绑定挂载是调度器为任务部署容器的主机上的文件系统路径。Docker 将路径挂载到容器中。在 swarm 为任务初始化容器之前，文件系统路径必须存在。

以下示例显示绑定挂载语法：

- 要挂载读写绑定：

  ```console
  $ docker service create \
    --mount type=bind,src=<HOST-PATH>,dst=<CONTAINER-PATH> \
    --name myservice \
    <IMAGE>
  ```

- 要挂载只读绑定：

  ```console
  $ docker service create \
    --mount type=bind,src=<HOST-PATH>,dst=<CONTAINER-PATH>,readonly \
    --name myservice \
    <IMAGE>
  ```

> [!IMPORTANT]
>
> 绑定挂载可能很有用，但它们也可能导致问题。在大多数情况下，建议您对应用程序进行架构设计，使得从主机挂载路径不是必需的。主要风险包括以下内容：
>
> - 如果您将主机路径绑定挂载到服务的容器中，该路径必须存在于每个 swarm 节点上。Docker swarm 模式调度器可以在满足资源可用性要求并满足您指定的所有约束和放置偏好的任何机器上调度容器。
>
> - 如果 Docker swarm 模式调度器变得不健康或无法访问，它可能会随时重新调度正在运行的服务容器。
>
> - 主机绑定挂载是不可移植的。当您使用绑定挂载时，不能保证您的应用程序在开发环境中的运行方式与在生产环境中相同。

### 使用模板创建服务

您可以使用 Go 的 [text/template](https://golang.org/pkg/text/template/) 包提供的语法为 `service create` 的某些标志使用模板。

支持以下标志：

- `--hostname`
- `--mount`
- `--env`

Go 模板的有效占位符：

| 占位符            | 描述       |
|:------------------|:---------------|
| `.Service.ID`     | 服务 ID     |
| `.Service.Name`   | 服务名称   |
| `.Service.Labels` | 服务标签 |
| `.Node.ID`        | 节点 ID        |
| `.Node.Hostname`  | 节点主机名  |
| `.Task.Name`      | 任务名称      |
| `.Task.Slot`      | 任务槽      |

#### 模板示例

此示例根据服务的名称和容器运行的节点的 ID 设置创建的容器的模板：


```console
$ docker service create --name hosttempl \
                        --hostname="{{.Node.ID}}-{{.Service.Name}}"\
                         busybox top
```


要查看使用模板的结果，请使用 `docker service ps` 和 `docker inspect` 命令。

```console
$ docker service ps va8ew30grofhjoychbr6iot8c

ID            NAME         IMAGE                                                                                   NODE          DESIRED STATE  CURRENT STATE               ERROR  PORTS
wo41w8hg8qan  hosttempl.1  busybox:latest@sha256:29f5d56d12684887bdfa50dcd29fc31eea4aaf4ad3bec43daf19026a7ce69912  2e7a8a9c4da2  Running        Running about a minute ago
```


```console
$ docker inspect --format="{{.Config.Hostname}}" hosttempl.1.wo41w8hg8qanxwjwsg4kxpprj
```


## 了解更多

* [Swarm 管理指南](/engine/swarm/admin_guide)
* [Docker Engine 命令行参考](/reference/cli/docker/)
* [Swarm 模式教程](/engine/swarm/swarm-tutorial/)
