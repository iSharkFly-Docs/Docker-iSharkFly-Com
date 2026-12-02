---
title: 本地开发和测试
description: 在 Docker Sandboxes 中构建、测试和连接到开发服务。
---

# 本地开发和测试

本页描述本地沙箱、宿主机服务和本地端口映射。有关云端点，请参见[公开端口](/ai/sandboxes/cloud/usage#expose-a-port)。

使用沙箱的私有运行时来构建镜像、运行测试，并将本地工具连接到跨沙箱边界的开发服务。

## 在沙箱内构建和测试

智能体在沙箱内拥有 sudo 访问权限，因此它们可以安装软件包、启动数据库、运行测试依赖项，并准备它们需要的环境。已安装的软件包在沙箱的生命周期内持久保存。对于重复设置，使用[自定义](/ai/sandboxes/customize/)将环境打包为模板或工具包。

智能体还可以构建 Docker 镜像、运行容器并使用 [Compose](/compose/)。所有内容都在沙箱的私有 Docker 守护进程内运行，因此智能体启动的容器永远不会出现在宿主机的 `docker ps` 中。当你删除沙箱时，其中的所有镜像、容器和卷都会随之删除。

此模式适用于智能体需要运行项目的测试套件或检查它启动的服务的任务。如果你需要从宿主机访问该服务，请在创建沙箱时发布端口，或稍后使用 `sbx port publish` 发布它。

## 本地服务

当沙箱化的智能体启动开发服务器时，或当智能体需要调用在宿主机上运行的服务时，使用此工作流程。

### 访问沙箱中的服务

沙箱是[网络隔离](/ai/sandboxes/security/isolation)的——默认情况下，你的浏览器或本地工具无法访问在沙箱内运行的服务器。`8080:3000` 的端口映射将沙箱端口 3000 发布到宿主机端口 8080。

如果你知道需要哪些端口，请在创建沙箱时发布它们：

```console
$ sbx run --publish 8080:3000 --name my-sandbox claude
```

对于现有沙箱，使用 `sbx port publish` 从宿主机转发流量。在已停止的本地沙箱上发布端口会首先启动它。

除非沙箱处于分离状态或另一个会话使其保持运行，否则它会在命令退出后不久停止。参见[端口发布和沙箱生命周期](/ai/sandboxes/usage#publish-ports)。

常见情况：智能体已启动开发服务器或 API，你想在浏览器中打开它或针对它运行测试。

```console
$ sbx port publish my-sandbox 8080:3000
$ open http://localhost:8080
```

要让操作系统选择一个空闲的宿主机端口，而不是自己选择一个，只需指定沙箱端口。在沙箱运行时，使用 `sbx port ls` 检查分配了哪个宿主机端口：

```console
$ sbx port publish my-sandbox 3000
$ sbx port ls my-sandbox
```

`sbx ls` 在每个沙箱旁边显示活动的端口映射：

```console
$ sbx ls
SANDBOX      AGENT    STATUS      PORTS                       WORKSPACE         CREATED
my-sandbox   claude   ● running   127.0.0.1:8080->3000/tcp4    /home/user/proj    2m
```

要停止转发端口：

```console
$ sbx port unpublish my-sandbox 8080:3000
```

要使服务可访问，它必须在沙箱内监听所有接口，而不仅仅是 `127.0.0.1`。将其绑定到 `0.0.0.0` 用于 IPv4 或 `[::]` 用于 IPv4 和 IPv6。大多数开发服务器需要类似 `--host 0.0.0.0` 的标志来做到这一点。

在宿主机上，已发布的端口绑定 IPv4 (`127.0.0.1`)，除非你指定另一个协议，因此 `http://localhost:<port>/` 可以访问监听 IPv4 的服务，无论你的解析器为 `localhost` 选择了哪个地址。指定显式的 IPv6 宿主机地址，例如 `--publish [::1]:8080:3000`，会将协议默认为 `tcp6`。要在两个地址族上发布，使用 `--publish 8080:3000/tcp`，对于仅 IPv6，使用 `/tcp6`。这两者都要求沙箱化的服务也监听 IPv6——将其绑定到 `[::]`——否则通过 `::1` 到达的客户端的连接会被接受然后重置。

已停止的沙箱保留其端口映射，`sbx port ls` 将其列为 `inactive`，但不转发流量。当你再次启动沙箱时，`sbx` 会重新发布它们。显式的宿主机端口会被重用，而使用操作系统分配的宿主机端口发布的端口（例如 `--publish 3000`）在每次启动时会获得不同的宿主机端口。检查 `sbx port ls my-sandbox` 以找到它。如果在重启时显式的宿主机端口已被使用，CLI 或仪表板会提示你选择另一个。删除沙箱会释放其端口。

当 `sbx run` 重新附加到现有沙箱时，它会忽略 `--publish`。使用 `sbx port publish` 在该沙箱上发布端口。要停止转发，`sbx port unpublish my-sandbox 8080:3000` 删除单个映射，`sbx port unpublish my-sandbox 3000` 删除映射到沙箱端口 3000 的每个宿主机端口。

### 从沙箱访问宿主机服务

在宿主机上运行的服务可以从沙箱内使用主机名 `host.docker.internal` 访问。使用它而不是 `127.0.0.1` 或你的机器的本地网络 IP 地址，它们无法从沙箱内访问。

沙箱代理在转发请求之前将 `host.docker.internal` 转换为 `localhost`，因此你必须将带有特定端口的 `localhost` 地址添加到你的网络策略允许列表：

```console
$ sbx policy allow network localhost:11434
```

然后在指向宿主机服务的任何配置或请求中使用 `host.docker.internal`。例如，要从沙箱 shell 验证连接性：

```console
$ curl http://host.docker.internal:11434
```
