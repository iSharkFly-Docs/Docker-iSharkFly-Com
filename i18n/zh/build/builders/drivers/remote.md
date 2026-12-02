---
title: Remote 驱动程序
description: |-
  Remote 驱动程序允许你连接到你手动设置和配置的远程 BuildKit 实例。
---

# Remote 驱动程序

Buildx remote 驱动程序允许更复杂的自定义构建工作负载，使你能够连接到外部管理的 BuildKit 实例。这对于需要手动管理 BuildKit 守护进程的场景，或者从其他来源暴露 BuildKit 守护进程的场景非常有用。

## 概要

```console
$ docker buildx create \
  --name remote \
  --driver remote \
  tcp://localhost:1234
```

下表描述了可以传递给 `--driver-opt` 的可用驱动程序特定选项：

| 参数           | 类型    | 默认值             | 描述                                                           |
| -------------- | ------- | ------------------ | -------------------------------------------------------------- |
| `key`          | String  |                    | 设置 TLS 客户端密钥。                                           |
| `cert`         | String  |                    | 要呈现给 `buildkitd` 的 TLS 客户端证书的绝对路径。               |
| `cacert`       | String  |                    | 用于验证的 TLS 证书颁发机构的绝对路径。                          |
| `servername`   | String  | 端点主机名         | 请求中使用的 TLS 服务器名称。                                    |
| `default-load` | Boolean | `false`            | 自动将镜像加载到 Docker Engine 镜像存储。                        |

## 示例：通过 Unix 套接字连接远程 BuildKit

本指南向你展示如何创建一个 BuildKit 守护进程监听 Unix 套接字的设置，并让 Buildx 通过它连接。

1. 确保已安装 [BuildKit](https://github.com/moby/buildkit)。

   例如，你可以使用以下命令启动 buildkitd 实例：

   ```console
   $ sudo ./buildkitd --group $(id -gn) --addr unix://$HOME/buildkitd.sock
   ```

   或者，参考 [Rootless Buildkit 文档](https://github.com/moby/buildkit/blob/master/docs/rootless.md)以 rootless 模式运行 buildkitd，或者参考 [BuildKit systemd 示例](https://github.com/moby/buildkit/tree/master/examples/systemd)将其作为 systemd 服务运行。

2. 检查是否有可以连接的 Unix 套接字。

   ```console
   $ ls -lh /home/user/buildkitd.sock
   srw-rw---- 1 root user 0 May  5 11:04 /home/user/buildkitd.sock
   ```

3. 使用 remote 驱动程序将 Buildx 连接到它：

   ```console
   $ docker buildx create \
     --name remote-unix \
     --driver remote \
     unix://$HOME/buildkitd.sock
   ```

4. 使用 `docker buildx ls` 列出可用的构建器。然后你应该在其中看到 `remote-unix`：

   ```console
   $ docker buildx ls
   NAME/NODE           DRIVER/ENDPOINT                        STATUS  PLATFORMS
   remote-unix         remote
     remote-unix0      unix:///home/.../buildkitd.sock        running linux/amd64, linux/amd64/v2, linux/amd64/v3, linux/386
   default *           docker
     default           default                                running linux/amd64, linux/386
   ```

你可以使用 `docker buildx use remote-unix` 将此新构建器切换为默认构建器，或者使用 `--builder` 为每个构建指定它：

```console
$ docker buildx build --builder=remote-unix -t test --load .
```

请记住，如果你想将构建结果加载到 Docker 守护进程中，需要使用 `--load` 标志。

## 示例：Docker 容器中的远程 BuildKit

本指南将向你展示如何通过手动启动 BuildKit Docker 容器并使用 Buildx remote 驱动程序连接到它来创建类似于 `docker-container` 驱动程序的设置。此过程将手动创建一个容器并通过其暴露的端口访问它。（你可能最好只使用通过 Docker 守护进程连接到 BuildKit 的 `docker-container` 驱动程序，但这是为了说明目的。）

1. 为 BuildKit 生成证书。

   你可以使用此 [bake 定义](https://github.com/moby/buildkit/blob/master/examples/create-certs)作为起点：

   ```console
   SAN="localhost 127.0.0.1" docker buildx bake "https://github.com/moby/buildkit.git#master:examples/create-certs"
   ```

   请注意，虽然可以在不使用 TLS 的情况下通过 TCP 暴露 BuildKit，但不建议这样做。这样做会允许在没有凭据的情况下任意访问 BuildKit。

2. 使用 `.certs/` 中生成的证书，启动容器：

   ```console
   $ docker run -d --rm \
     --name=remote-buildkitd \
     --privileged \
     -p 1234:1234 \
     -v $PWD/.certs:/etc/buildkit/certs \
     moby/buildkit:latest \
     --addr tcp://0.0.0.0:1234 \
     --tlscacert /etc/buildkit/certs/daemon/ca.pem \
     --tlscert /etc/buildkit/certs/daemon/cert.pem \
     --tlskey /etc/buildkit/certs/daemon/key.pem
   ```

   此命令启动一个 BuildKit 容器并将守护进程的端口 1234 暴露给 localhost。

3. 使用 Buildx 连接到此运行的容器：

   ```console
   $ docker buildx create \
     --name remote-container \
     --driver remote \
     --driver-opt cacert=${PWD}/.certs/client/ca.pem,cert=${PWD}/.certs/client/cert.pem,key=${PWD}/.certs/client/key.pem,servername=<TLS_SERVER_NAME> \
     tcp://localhost:1234
   ```

   或者，使用 `docker-container://` URL 方案连接到 BuildKit 容器而不指定端口：

   ```console
   $ docker buildx create \
     --name remote-container \
     --driver remote \
     docker-container://remote-container
   ```

## 示例：Kubernetes 中的远程 BuildKit

本指南将向你展示如何通过手动创建 BuildKit `Deployment` 来创建类似于 `kubernetes` 驱动程序的设置。虽然 `kubernetes` 驱动程序会在底层执行此操作，但有时可能希望手动扩展 BuildKit。此外，当从 Kubernetes Pod 内部执行构建时，需要在每个 Pod 中重新创建 Buildx 构建器或在它们之间复制。

1. 按照 [BuildKit 文档中的说明](https://github.com/moby/buildkit/tree/master/examples/kubernetes)创建 `buildkitd` 的 Kubernetes 部署。

   使用 [create-certs.sh](https://github.com/moby/buildkit/blob/master/examples/kubernetes/create-certs.sh) 脚本为 BuildKit 守护进程和客户端创建证书，并创建一个带有连接到它们的服务的 BuildKit Pod 部署。

2. 假设服务名为 `buildkitd`，在 Buildx 中创建一个远程构建器，确保列出的证书文件存在：

   ```console
   $ docker buildx create \
     --name remote-kubernetes \
     --driver remote \
     --driver-opt cacert=${PWD}/.certs/client/ca.pem,cert=${PWD}/.certs/client/cert.pem,key=${PWD}/.certs/client/key.pem \
     tcp://buildkitd.default.svc:1234
   ```

请注意，这仅在集群内部有效，因为 BuildKit 设置指南只创建了一个 `ClusterIP` 服务。要远程访问构建器，你可以设置和使用入口，这超出了本指南的范围。

### 调试 Kubernetes 中的远程构建器

如果你在访问部署在 Kubernetes 中的远程构建器时遇到问题，可以使用 `kube-pod://` URL 方案通过 Kubernetes API 直接连接到 BuildKit Pod。请注意，此方法仅连接到部署中的单个 Pod。

```console
$ kubectl get pods --selector=app=buildkitd -o json | jq -r '.items[].metadata.name'
buildkitd-XXXXXXXXXX-xxxxx
$ docker buildx create \
  --name remote-container \
  --driver remote \
  kube-pod://buildkitd-XXXXXXXXXX-xxxxx
```

或者，使用 `kubectl` 的端口转发机制：

```console
$ kubectl port-forward svc/buildkitd 1234:1234
```

然后你可以将 remote 驱动程序指向 `tcp://localhost:1234`。
