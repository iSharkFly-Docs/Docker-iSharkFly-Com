---
title: 已弃用的 Docker Engine 功能
description: 已弃用的功能。
---

# 已弃用的 Docker Engine 功能

<!-- This file is maintained within the docker/cli GitHub
     repository at https://github.com/docker/cli/. Make all
     pull requests against that repo. If you see this file in
     another repository, consider it read-only there, as it will
     periodically be overwritten by the definitive file. Pull
     requests which include edits to this file in other repositories
     will be rejected.
-->

本页面提供了 Engine 中已弃用功能的概述。打包和支持的（Linux）发行版的变更不包括在内。要了解 Linux 发行版的支持终止信息，请参阅[发布说明](https://docs.docker.com/engine/release-notes/)。

## 功能弃用策略

随着 Docker 的变更，可能会需要删除或替换现有功能为更新的功能。在现有功能被删除之前，它会在文档中被标记为"已弃用"，并在 Docker 中至少保留一个稳定版本，除非另有明确说明。之后可能会被删除。

用户应该注意每个版本的已弃用功能列表，并尽快规划从这些功能迁移，并（如果适用）转向替代功能。

## 已弃用的 engine 功能

下表提供了当前已弃用功能状态的概述：

- **已弃用**：该功能被标记为"已弃用"，不应再使用。

  该功能可能会在未来版本中被删除、禁用或更改行为。_"已弃用"_列包含该功能被标记为已弃用的版本，而_"删除"_列包含该功能计划被删除的暂定版本。如果_"删除"_列中没有包含版本，则尚未决定删除的版本。

- **已删除**：该功能已被删除、禁用或隐藏。

  请参阅相关章节了解详情。某些功能是"软"弃用，这意味着它们为了向后兼容性仍然可以使用，并允许用户迁移到替代方案。在这种情况下，可能会打印警告，用户不应依赖此功能。

| 状态     | 功能                                                                                                                            | 已弃用 | 删除   |
|----------|---------------------------------------------------------------------------------------------------------------------------------|--------|--------|
| 已弃用   | [支持 cgroup v1](#support-for-cgroup-v1)                                                                                        | v29.0  | -      |
| 已弃用   | [`docker commit` 的 `--pause` 选项](#--pause-option-on-docker-commit)                                                          | v29.0  | v30.0  |
| 已弃用   | [传统链接环境变量](#legacy-links-environment-variables)                                                                         | v28.4  | v30.0  |
| 已弃用   | [TLS 标志引号值的特殊处理](#special-handling-for-quoted-values-for-tls-flags)                                                   | v28.4  | v29.0  |
| 已弃用   | [inspect API 中镜像 Config 的空/nil 字段](#emptynil-fields-in-image-config-from-inspect-api)                                   | v28.3  | v29.0  |
| 已弃用   | [推送非分发工件的配置](#configuration-for-pushing-non-distributable-artifacts)                                                   | v28.0  | v29.0  |
| 已弃用   | [`docker stop` 和 `docker restart` 的 `--time` 选项](#--time-option-on-docker-stop-and-docker-restart)                        | v28.0  | -      |
| 已删除   | [镜像 inspect 中的非标准字段](#non-standard-fields-in-image-inspect)                                                            | v27.0  | v28.2  |
| 已删除   | [API CORS 头](#api-cors-headers)                                                                                                | v27.0  | v28.0  |
| 已删除   | [Graphdriver 插件（实验性）](#graphdriver-plugins-experimental)                                                                 | v27.0  | v28.0  |
| 已弃用   | [未认证的 TCP 连接](#unauthenticated-tcp-connections)                                                                           | v26.0  | v28.0  |
| 已删除   | [镜像 inspect 中的 `Container` 和 `ContainerConfig` 字段](#container-and-containerconfig-fields-in-image-inspect)              | v25.0  | v26.0  |
| 已删除   | [弃用传统 API 版本](#deprecate-legacy-api-versions)                                                                             | v25.0  | v26.0  |
| 已删除   | [网络 Aliases 字段中的容器短 ID](#container-short-id-in-network-aliases-field)                                                  | v25.0  | v26.0  |
| 已删除   | [Mount `bind-nonrecursive` 选项](#mount-bind-nonrecursive-option)                                                              | v25.0  | v29.0  |
| 已删除   | [IsAutomated 字段和 `docker search` 的 `is-automated` 过滤器](#isautomated-field-and-is-automated-filter-on-docker-search)    | v25.0  | v28.2  |
| 已删除   | [logentries 日志驱动](#logentries-logging-driver)                                                                               | v24.0  | v25.0  |
| 已删除   | [守护进程的 OOM 分数调整](#oom-score-adjust-for-the-daemon)                                                                     | v24.0  | v25.0  |
| 已删除   | [BuildKit 构建信息](#buildkit-build-information)                                                                                | v23.0  | v24.0  |
| 已弃用   | [Linux 镜像的传统构建器](#legacy-builder-for-linux-images)                                                                      | v23.0  | -      |
| 已弃用   | [传统构建器回退](#legacy-builder-fallback)                                                                                      | v23.0  | -      |
| 已删除   | [CentOS 7 和 RHEL 7 上的 Btrfs 存储驱动](#btrfs-storage-driver-on-centos-7-and-rhel-7)                                         | v20.10 | v23.0  |
| 已删除   | [对加密 TLS 私钥的支持](#support-for-encrypted-tls-private-keys)                                                                | v20.10 | v23.0  |
| 已删除   | [Kubernetes 堆栈和上下文支持](#kubernetes-stack-and-context-support)                                                            | v20.10 | v23.0  |
| 已删除   | [从不合规的镜像仓库拉取镜像](#pulling-images-from-non-compliant-image-registries)                                               | v20.10 | v28.2  |
| 已删除   | [Windows 上的 Linux 容器（LCOW）](#linux-containers-on-windows-lcow-experimental)                                               | v20.10 | v23.0  |
| 已弃用   | [cgroups v1 的 BLKIO 权重选项](#blkio-weight-options-with-cgroups-v1)                                                          | v20.10 | -      |
| 已删除   | [内核内存限制](#kernel-memory-limit)                                                                                            | v20.10 | v23.0  |
| 已删除   | [使用外部键值存储的经典 Swarm 和 overlay 网络](#classic-swarm-and-overlay-networks-using-cluster-store)                        | v20.10 | v23.0  |
| 已删除   | [对传统 `~/.dockercfg` 认证配置文件的支持](#support-for-legacy-dockercfg-configuration-files)                                  | v20.10 | v23.0  |
| 已弃用   | [CLI 插件支持](#cli-plugins-support)                                                                                            | v20.10 | -      |
| 已弃用   | [Dockerfile 传统 `ENV name value` 语法](#dockerfile-legacy-env-name-value-syntax)                                               | v20.10 | -      |
| 已删除   | [`docker build --stream` 标志（实验性）](#docker-build---stream-flag-experimental)                                              | v20.10 | v20.10 |
| 已删除   | [`fluentd-async-connect` 日志选项](#fluentd-async-connect-log-opt)                                                             | v20.10 | v28.0  |
| 已删除   | [实验性 CLI 功能的配置选项](#configuration-options-for-experimental-cli-features)                                               | v19.03 | v23.0  |
| 已删除   | [使用镜像清单 v2 schema 1 推送和拉取](#pushing-and-pulling-with-image-manifest-v2-schema-1)                                    | v19.03 | v28.2  |
| 已删除   | [`docker engine` 子命令](#docker-engine-subcommands)                                                                            | v19.03 | v20.10 |
| 已删除   | [顶级 `docker deploy` 子命令（实验性）](#top-level-docker-deploy-subcommand-experimental)                                      | v19.03 | v20.10 |
| 已删除   | [使用"dab"文件的 `docker stack deploy`（实验性）](#docker-stack-deploy-using-dab-files-experimental)                           | v19.03 | v20.10 |
| 已删除   | [对 `overlay2.override_kernel_check` 存储选项的支持](#support-for-the-overlay2override_kernel_check-storage-option)            | v19.03 | v24.0  |
| 已删除   | [AuFS 存储驱动](#aufs-storage-driver)                                                                                           | v19.03 | v24.0  |
| 已删除   | [传统"overlay"存储驱动](#legacy-overlay-storage-driver)                                                                         | v18.09 | v24.0  |
| 已删除   | [Device mapper 存储驱动](#device-mapper-storage-driver)                                                                         | v18.09 | v25.0  |
| 已删除   | [在 engine 标签中使用保留的命名空间](#use-of-reserved-namespaces-in-engine-labels)                                             | v18.06 | v20.10 |
| 已删除   | [`--disable-legacy-registry` 守护进程覆盖选项](#--disable-legacy-registry-override-daemon-option)                              | v17.12 | v19.03 |
| 已删除   | [与 V1 仓库交互](#interacting-with-v1-registries)                                                                               | v17.06 | v17.12 |
| 已删除   | [异步 `service create` 和 `service update` 作为默认值](#asynchronous-service-create-and-service-update-as-default)             | v17.05 | v17.10 |
| 已删除   | [`dockerd` 上的 `-g` 和 `--graph` 标志](#-g-and---graph-flags-on-dockerd)                                                      | v17.05 | v23.0  |
| 已弃用   | [NetworkSettings 中的顶级网络属性](#top-level-network-properties-in-networksettings)                                            | v1.13  | v17.12 |
| 已删除   | [`/images/json` 端点的 `filter` 选项](#filter-option-for-imagesjson-endpoint)                                                  | v1.13  | v20.10 |
| 已删除   | [`repository:shortid` 镜像引用](#repositoryshortid-image-references)                                                            | v1.13  | v17.12 |
| 已删除   | [`docker daemon` 子命令](#docker-daemon-subcommand)                                                                             | v1.13  | v17.12 |
| 已删除   | [engine 标签中具有冲突值的重复键](#duplicate-keys-with-conflicting-values-in-engine-labels)                                    | v1.13  | v17.12 |
| 已弃用   | [Dockerfile 中的 `MAINTAINER`](#maintainer-in-dockerfile)                                                                       | v1.13  | -      |
| 已弃用   | [不带版本的 API 调用](#api-calls-without-a-version)                                                                             | v1.13  | v17.12 |
| 已删除   | [overlay/overlay2 的后端文件系统不支持 `d_type`](#backing-filesystem-without-d_type-support-for-overlayoverlay2)               | v1.13  | v17.12 |
| 已删除   | [`docker search` 的 `--automated` 和 `--stars` 标志](#--automated-and---stars-flags-on-docker-search)                          | v1.12  | v20.10 |
| 已弃用   | [`--help` 的 `-h` 简写](#-h-shorthand-for---help)                                                                               | v1.12  | v17.09 |
| 已删除   | [`docker login` 的 `-e` 和 `--email` 标志](#-e-and---email-flags-on-docker-login)                                              | v1.11  | v17.06 |
| 已弃用   | [`docker run` 的 `--security-opt` 标志的分隔符（`:`）](#separator--of---security-opt-flag-on-docker-run)                       | v1.11  | v17.06 |
| 已弃用   | [默认桥接网络上的链接](#links-on-the-default-bridge-network)                                                                    | v1.10  | -      |
| 已弃用   | [API 中的模糊事件字段](#ambiguous-event-fields-in-api)                                                                          | v1.10  | -      |
| 已删除   | [`docker tag` 的 `-f` 标志](#-f-flag-on-docker-tag)                                                                             | v1.10  | v1.12  |
| 已删除   | [API 容器启动时的 HostConfig](#hostconfig-at-api-container-start)                                                               | v1.10  | v1.12  |
| 已删除   | [`docker ps` 的 `--before` 和 `--since` 标志](#--before-and---since-flags-on-docker-ps)                                        | v1.10  | v1.12  |
| 已删除   | [驱动特定的日志标签](#driver-specific-log-tags)                                                                                 | v1.9   | v1.12  |
| 已删除   | [Docker Content Trust `ENV` 密码变量名称更改](#docker-content-trust-env-passphrase-variables-name-change)                      | v1.9   | v1.12  |
| 已删除   | [`/containers/(id or name)/copy` 端点](#containersid-or-namecopy-endpoint)                                                     | v1.8   | v1.12  |
| 已删除   | [LXC 内置执行驱动](#lxc-built-in-exec-driver)                                                                                   | v1.8   | v1.10  |
| 已删除   | [旧命令行选项](#old-command-line-options)                                                                                       | v1.8   | v1.10  |
| 已删除   | [`dockerd` 的 `--api-enable-cors` 标志](#--api-enable-cors-flag-on-dockerd)                                                    | v1.6   | v17.09 |
| 已删除   | [`docker commit` 的 `--run` 标志](#--run-flag-on-docker-commit)                                                                | v0.10  | v1.13  |
| 已删除   | [`docker import` 的三参数形式](#three-arguments-form-in-docker-import)                                                          | v0.6.7 | v1.12  |

### 支持 cgroup v1

**已弃用版本：v29.0**

在 v29.0 版本中，对 cgroup v1 的支持已被弃用，但它将继续被支持到 2029 年 5 月。
2029 年 5 月的最新版本不一定会支持 cgroup v1，
但至少会有一个维护分支支持 cgroup v1。

可以通过运行 `docker info` 命令来检查当前使用的 cgroup 版本：

```console
$ docker info
<...>
Server:
 <...>
 Cgroup Version: 2
 <...>
```

### `docker commit` 的 `--pause` 选项

**已弃用版本：v29.0**

**计划删除版本：v30.0**

自 Docker v1.1.0 以来，`--pause` 选项默认启用，以防止在不一致的状态下提交容器，但可以通过设置 `--pause=false` 选项来禁用。在 docker CLI v29.0 中，此标志被替换为 `--no-pause` 标志。`--pause` 选项在 v29.0 版本中仍然有效，会打印弃用警告，但将在 docker CLI v30 中删除。

### 传统链接环境变量

**已弃用版本：v28.4**

**默认禁用版本：v29.0**

**计划删除版本：v30.0**

附加到默认桥接网络的容器可以指定"传统链接"（例如在 CLI 上使用 `--links`）以访问附加到该网络的其他容器。链接容器（即使用 `--links` 创建的容器）会自动获取指定链接容器 IP 地址和端口映射的环境变量。但是，这些环境变量以链接容器的名称为前缀，使得它们不实用。

从 Docker v29.0 开始，默认情况下不再设置这些环境变量。仍然依赖它们的用户可以在启动 Docker Engine 时设置环境变量 `DOCKER_KEEP_DEPRECATED_LEGACY_LINKS_ENV_VARS=1`。

对传统链接环境变量的支持以及 `DOCKER_KEEP_DEPRECATED_LEGACY_LINKS_ENV_VARS` 将在 Docker Engine v30.0 中删除。

### TLS 标志引号值的特殊处理

**已弃用版本：v28.4**

**计划删除版本：v29.0**

`--tlscacert`、`--tlscert` 和 `--tlskey` 命令行标志对处理包含在引号（`"` 或 `'`）中的值有非标准行为。
通常，引号由 shell 处理，例如，在以下示例中，shell 在将值传递给 `docker` CLI 之前负责处理引号：

```console
docker --some-option "some-value-in-quotes" ...
```

但是，当使用等号（`=`）传递值时，可能不会发生这种情况，值可能会包括引号处理；

```console
docker --some-option="some-value-in-quotes" ...
```

这导致了"Docker Machine"的问题，它在 `docker-machine config` 输出中使用了这种格式，CLI 对这些标志进行了特殊的非标准处理。

Docker Machine 已经停止维护，这种特殊处理使得标志值的处理与使用的其他标志不一致，因此此行为已被弃用。依赖此行为的用户建议使用标志和其值之间的空格来指定引用值，如上所示。

### inspect API 中镜像 Config 的空/nil 字段

**已弃用版本：v28.3**

**计划删除版本：v29.0**

`docker image inspect` 返回的 `Config` 字段（以及 `GET /images/{name}/json` API 端点）当前包含某些字段，即使它们为空或 nil。
从 Docker v29.0 开始，当以下字段包含空值或默认值时，将从 API 响应中省略：

- `Cmd`
- `Entrypoint`
- `Env`
- `Labels`
- `OnBuild`
- `User`
- `Volumes`
- `WorkingDir`

使用镜像 inspect API 的应用程序应该更新以优雅地处理这些字段的缺失，将缺失的字段视为具有其默认/空值。

对于对应于 Docker v29.0 的 API 版本，这些字段在为空时将被省略。当使用请求较旧 API 版本的客户端时，它们将继续包含在内以保持向后兼容性。

### 推送非分发工件的配置

**已弃用版本：v28.0**

**计划删除版本：v29.0**

非分发工件（也称为外部层）在 docker v1.12 中引入，以适应 Windows 镜像，其 EULA 不允许通过 Microsoft 托管以外的仓库分发层。外部/非分发层的概念在 [oci#233] 中被 OCI 分发规范采用。这些限制后来被放宽，允许通过非公共仓库分发这些镜像，为此在 Docker v17.0.6.0 中添加了配置。

2022 年，Microsoft 更新了 EULA 并[删除了这些限制][msft-3645201]，随后 OCI 分发规范在 [oci#965] 中弃用了外部层。2023 年，Microsoft [删除了外部数据层的使用][msft-3846833]，使此功能过时。

Docker v28.0 弃用了 `--allow-nondistributable-artifacts` 守护进程标志和 `daemon.json` 中相应的 `allow-nondistributable-artifacts` 字段。设置任一选项都不再生效，但添加了弃用警告日志以提高对弃用的认识。此警告计划在 Docker v29.0 中变成错误。

因此，建议当前使用这些选项的用户从其配置中删除此选项，以防止在升级到 Docker v29.0 时守护进程无法启动。

`GET /info` API 响应的 `RegistryConfig` 中的 `AllowNondistributableArtifactsCIDRs` 和 `AllowNondistributableArtifactsHostnames` 字段也已弃用。对于 API 版本 v1.48 及更低版本，这些字段仍然包含在响应中，但始终为 `null`。在 API 版本 v1.49 及更高版本中，该字段将被完全省略。

[oci#233]: https://github.com/opencontainers/image-spec/pull/233
[oci#965]: https://github.com/opencontainers/image-spec/pull/965
[msft-3645201]: https://techcommunity.microsoft.com/blog/containers/announcing-windows-container-base-image-redistribution-rights-change/3645201
[msft-3846833]: https://techcommunity.microsoft.com/blog/containers/announcing-removal-of-foreign-layers-from-windows-container-images/3846833

### `docker stop` 和 `docker restart` 的 `--time` 选项

**已弃用版本：v28.0**

`docker stop`、`docker container stop`、`docker restart` 和 `docker container restart` 命令的 `--time` 选项已重命名为 `--timeout`，以与其他超时选项的使用保持一致。`--time` 选项现在已被弃用并隐藏，但为了向后兼容性仍然有效。鼓励用户改为使用 `--timeout` 选项。

### 镜像 inspect 中的非标准字段

**已弃用版本：v27.0**

**已删除版本：v28.2**

`docker image inspect` 中显示的 `Config` 字段（以及 `GET /images/{name}/json` API 端点返回的）返回的附加字段不是镜像配置的一部分，也不是 [Docker 镜像规范]和 [OCI 镜像规范]的一部分。

这些字段从不设置（并始终返回类型的默认值），但在留空时不会在响应中省略。由于这些字段不打算成为镜像配置响应的一部分，因此它们被弃用，并将在下一个版本的 API 中删除。

以下字段不是底层镜像 `Config` 字段的一部分，并在 API v1.50 及更新版本的 API 响应中删除，对应于 v28.2。当使用使用较旧 API 版本的客户端时，它们将继续包含：

- `Hostname`
- `Domainname`
- `AttachStdin`
- `AttachStdout`
- `AttachStderr`
- `Tty`
- `OpenStdin`
- `StdinOnce`
- `Image`
- `NetworkDisabled`（除非在较旧的 API 版本上设置，否则省略）
- `MacAddress`（除非在较旧的 API 版本上设置，否则省略）
- `StopTimeout`（除非在较旧的 API 版本上设置，否则省略）

[Docker 镜像规范]: https://github.com/moby/docker-image-spec/blob/v1.3.1/specs-go/v1/image.go#L19-L32
[OCI 镜像规范]: https://github.com/opencontainers/image-spec/blob/v1.1.0/specs-go/v1/config.go#L24-L62

### Graphdriver 插件（实验性）

**已弃用版本：v27.0**

**默认禁用版本：v27.0**

**计划删除版本：v28.0**

[Graphdriver 插件](https://github.com/docker/cli/blob/v26.1.4/docs/extend/plugins_graphdriver.md)是一个实验性功能，允许使用自定义存储驱动程序扩展 Docker Engine，用于存储镜像和容器。此功能自诞生以来就没有维护。

对 graphdriver 插件的支持在 v27.0 中默认禁用，在 v28.0 中删除。建议使用此功能的用户改为将 Docker Engine 配置为使用 [containerd 镜像存储](https://docs.docker.com/storage/containerd/)和自定义[快照器](https://github.com/containerd/containerd/tree/v1.7.18/docs/snapshotters)

### API CORS 头

**已弃用版本：v27.0**

**默认禁用版本：v27.0**

**已删除版本：v28.0**

Docker 守护进程的 `api-cors-header` 配置选项不安全，因此已被弃用并计划删除。
错误设置此选项可能会留下一个窗口，让守护进程接受未经身份验证的跨源请求。

在 Docker Engine v27.0 中，仍然可以设置此标志，但除非同时将环境变量 `DOCKERD_DEPRECATED_CORS_HEADER` 设置为非空值，否则它没有效果。

此标志在 v28.0 中已完全删除。

对于依赖此选项从浏览器访问 Docker API 的授权插件和其他程序，这是一个破坏性的变更。如果需要通过浏览器访问 API，请使用反向代理。

### 未认证的 TCP 连接

**已弃用版本：v26.0**

**计划删除版本：v28.0**

配置 Docker 守护进程监听 TCP 地址将需要强制 TLS 验证。此更改旨在通过防止未经授权访问可能不安全的网络上的 Docker 守护进程来确保安全通信。此强制性 TLS 要求适用于除 `tcp://localhost` 之外的所有 TCP 地址。

在版本 27.0 及更高版本中，如果守护进程也配置为通过 TCP 接受远程连接，则指定 `--tls=false` 或 `--tlsverify=false` CLI 标志会导致守护进程无法启动。这也适用于 `daemon.json` 中的等效配置选项。

要便利通过 TCP 远程访问 Docker 守护进程，您需要实现 TLS 验证。这通过加密传输中的数据并提供相互身份验证机制来保护连接。

对于不需要远程守护进程访问的环境，我们建议将 Docker 守护进程绑定到 Unix 套接字。对于需要远程访问且 TLS 加密不可行的守护进程，您可能需要考虑使用 SSH 作为替代解决方案。

有关进一步信息、协助和配置 TLS（或 SSH）用于 Docker 守护进程的分步说明，请参阅[保护 Docker 守护进程套接字](/engine/security/protect-access)。

### 镜像 inspect 中的 `Container` 和 `ContainerConfig` 字段

**已弃用版本：v25.0**

**已删除版本：v26.0**

`docker inspect` 返回的 `Container` 和 `ContainerConfig` 字段主要是经典（非 BuildKit）镜像构建器的实现细节。这些字段不可移植，并且在使用基于 BuildKit 的构建器时为空（自 v23.0 以来默认启用）。这些字段在 v25.0 中被弃用，从 v26.0 开始省略（API 版本 v1.45 及更高版本）。如果需要镜像的镜像配置，可以从 `Config` 字段获取。

### 弃用传统 API 版本

**已弃用版本：v25.0**

**计划删除版本：v26.0**

Docker 守护进程提供版本化 API，以便与旧客户端向后兼容。Docker 客户端可以执行 API 版本协商，以选择守护进程支持的最新 API 版本（必要时降级到较旧版本的 API）。API 版本协商在 Docker v1.12.0（API 1.24）中引入，在此之前的客户端使用固定的 API 版本。

通过 v25.0 的 Docker Engine 版本为给定平台的稳定版本中包含的所有 [API 版本](https://docs.docker.com/engine/api/#api-version-matrix)提供支持。对于 Linux 上的 Docker 守护进程，支持的最早 API 版本是 1.12（对应于 Docker Engine v1.0.0），而对于 Windows 上的 Docker 守护进程，支持的最早 API 版本是 1.24（对应于 Docker Engine v1.12.0）。

对传统 API 版本的支持（在当前版本的 Docker Engine 上提供旧 API 版本）主要旨在提供与最近但仍受支持的客户端版本的兼容性，这是一个常见的场景（Docker 守护进程可能更新到最新版本，但并非所有客户端都可能是最新的，反之亦然）。对此之前的 API 版本的支持（由 EOL 版本的 Docker 守护进程提供的 API 版本）是在"尽力而为"的基础上提供的。

旧 API 版本的使用很少见，对传统 API 版本的支持涉及大量复杂性（Docker 1.0.0 是 10 年前发布的）。因此，我们将开始弃用对传统 API 版本的支持。

Docker Engine v25.0 默认禁用早于 1.24 的 API 版本（使 Linux 和 Windows 守护进程之间的最低支持 API 版本保持一致）。当连接使用早于 1.24 的 API 版本的客户端时，守护进程返回错误。以下示例将 Docker CLI 配置为使用 API 版本 1.23，这会产生错误：

```console
DOCKER_API_VERSION=1.23 docker version
Error response from daemon: client version 1.23 is too old. Minimum supported API version is 1.24,
upgrade your client to a newer version
```

在 Docker Engine v26 中，对低于 `1.24` 的 API 版本的支持已被永久删除，并且在随后的版本中，支持的最低 API 版本将逐步提高。

<!-- keeping the paragraphs below for when we incrementally raise the minimum API version -->
<!--
An environment variable (`DOCKER_MIN_API_VERSION`) is introduced that allows
re-enabling older API versions in the daemon. This environment variable must
be set in the daemon's environment (for example, through a [systemd override
file](https://docs.docker.com/config/daemon/systemd/)), and the specified
API version must be supported by the daemon (`1.24` or higher).

We do not recommend depending on the `DOCKER_MIN_API_VERSION` environment
variable other than for exceptional cases where it's not possible to update
old clients, and those clients must be supported.
-->

### 网络 Aliases 字段中的容器短 ID

**已弃用版本：v25.0**

**已删除版本：v26.0**

`docker inspect` 返回的 `Aliases` 字段一旦容器启动就包含容器短 ID。此行为在 v25.0 中被弃用，但保留到下一个版本 v26.0。从该版本开始，`Aliases` 字段将仅包含通过 `docker container create` 和 `docker run` 标志 `--network-alias` 设置的别名。

在 v25.0 中引入了一个新字段 `DNSNames`，包含容器名称（如果指定了一个）、主机名、网络别名以及容器短 ID，应该使用它代替 `Aliases` 字段。

### Mount `bind-nonrecursive` 选项

**已弃用版本：v25.0**

**已删除版本：v29.0**

`bind-nonrecursive` 选项被 [`bind-recursive`] 选项替换（参见 [cli-4316]，[cli-4671]）。该选项仍被接受，但打印弃用警告：

```console
bind-nonrecursive is deprecated, use bind-recursive=disabled instead
```

在 v29.0 版本中，此警告被删除，并返回错误。用户应改用等效的 `bind-recursive=disabled` 选项。

[`bind-recursive`]: https://docs.docker.com/engine/storage/bind-mounts/#recursive-mounts
[cli-4316]: https://github.com/docker/cli/pull/4316
[cli-4671]: https://github.com/docker/cli/pull/4671

### IsAutomated 字段和 `docker search` 的 `is-automated` 过滤器

**已弃用版本：v25.0**

**已删除版本：v28.2**

Docker Hub 的搜索 API 已经弃用了 `is_automated` 字段。因此，镜像搜索中的 `IsAutomated` 字段将来将始终设置为 `false`，搜索"is-automated=true"将不会产生任何结果。

在 v25.0 中，`AUTOMATED` 列已从默认的 `docker search` 和 `docker image search` 输出中删除，相应的 `IsAutomated` 模板在 v28.2 中已删除。

### Logentries 日志驱动

**已弃用版本：v24.0**

**已删除版本：v25.0**

logentries 服务 SaaS 于 2022 年 11 月 15 日关闭，使此日志驱动不再有效。用户不应再使用此日志驱动，该驱动已在 Docker 25.0 中删除。升级后，使用此日志驱动的现有容器将迁移到使用"local"日志驱动。

### 守护进程的 OOM 分数调整

**已弃用版本：v24.0**

**已删除版本：v25.0**

添加 `oom-score-adjust` 选项是为了防止守护进程在其他进程之前被 OOM 杀死。此选项主要是作为一种便利添加的，因为将守护进程作为 systemd 单元运行还不常见。

让守护进程设置自己的限制不是最佳实践，这最好由启动守护进程的进程管理器处理。

Docker v20.10 及更新版本默认情况下不再调整守护进程的 OOM 分数，而是将 OOM 分数设置为随包附带的 systemd 单元（OOMScoreAdjust）。

建议当前依赖此功能的用户在启动守护进程时使用 systemd 或其他方式调整守护进程的 OOM 分数。

### BuildKit 构建信息

**已弃用版本：v23.0**

**已删除版本：v24.0**

[构建信息](https://github.com/moby/buildkit/blob/v0.11/docs/buildinfo.md)结构在 [BuildKit v0.10.0](https://github.com/moby/buildkit/releases/tag/v0.10.0) 中引入，并使用构建元数据生成，允许您查看构建使用的所有源（镜像、Git 仓库）及其确切版本，以及传递给构建的配置。如果生成了镜像，此信息也会嵌入到镜像配置中。

### Linux 镜像的传统构建器

**已弃用版本：v23.0**

Docker v23.0 现在默认使用 BuildKit 构建 Linux 镜像，并使用 [Buildx](https://docs.docker.com/buildx/working-with-buildx/) CLI 组件进行 `docker build`。通过此更改，`docker build` 现在公开了 BuildKit 提供的所有高级功能，这些功能以前仅通过 `docker buildx` 子命令提供。

使用我们的 `.deb` 或 `.rpm` 包安装 `docker` CLI 时会自动安装 Buildx 组件，并且静态链接的二进制文件在 `download.docker.com` 和 Docker Hub 上的 [`docker/buildx-bin` 镜像](https://hub.docker.com/r/docker/buildx-bin)上都提供。有关安装 Buildx 组件的详细说明，请参阅 [Buildx 部分](http://docs.docker.com/go/buildx/)。

此版本标志着 Linux 镜像经典（"传统"）构建器弃用周期的开始。除了错误修复外，经典构建器不会进行主动开发。BuildKit 开发始于五年前，自 Docker 18.09 以来已离开"实验"阶段，并且已经是 [Docker Desktop](/desktop/previous-versions/3.x-mac#docker-desktop-320) 的默认构建器。虽然我们确信 BuildKit 对于一般使用来说是稳定的，但可能会有一些行为变化。如果您在使用 BuildKit 时遇到问题，我们鼓励您在 [GitHub 上的 BuildKit 问题跟踪器](https://github.com/moby/buildkit/){:target="_blank" rel="noopener" class="_"}中报告问题

> 用于构建 Windows 镜像的经典构建器
>
> BuildKit 尚不提供对构建 Windows 镜像的支持，`docker build` 继续使用经典构建器在 Windows 守护进程上构建本机 Windows 镜像。

### 传统构建器回退

**已弃用版本：v23.0**

[Docker v23.0 现在默认使用 BuildKit 构建 Linux 镜像](#legacy-builder-for-linux-images)，这需要 Buildx 组件使用 BuildKit 构建镜像。可能存在 Buildx 组件不可用且无法使用 BuildKit 的情况。

为了提供平滑过渡到 BuildKit 作为默认构建器，Docker v23.0 在某些情况下具有自动回退，或产生错误以帮助用户解决问题。

在用户未明确选择使用 BuildKit（即未设置 `DOCKER_BUILDKIT=1`）的情况下，CLI 自动回退到经典构建器，但打印弃用警告：

```text
DEPRECATED: The legacy builder is deprecated and will be removed in a future release.
            Install the buildx component to build images with BuildKit:
            https://docs.docker.com/go/buildx/
```

如果使用静态二进制文件安装 `docker` CLI，并且 Buildx 组件未安装或未正确安装，则可能会发生这种情况。这种回退将在未来版本中删除，因此我们建议[安装 Buildx 组件](https://docs.docker.com/go/buildx/)并使用 BuildKit 进行构建，或者使用 `DOCKER_BUILDKIT=0` 选择不使用 BuildKit。

如果您选择使用 BuildKit（`DOCKER_BUILDKIT=1`），但缺少 Buildx 组件，则会打印错误，并且 `docker build` 命令失败：

```text
ERROR: BuildKit is enabled but the buildx component is missing or broken.
       Install the buildx component to build images with BuildKit:
       https://docs.docker.com/go/buildx/
```

我们建议[安装 Buildx 组件](https://docs.docker.com/go/buildx/)以继续使用 BuildKit 进行构建，但或者，用户可以取消设置 `DOCKER_BUILDKIT` 环境变量以回退到传统构建器，或者使用 `DOCKER_BUILDKIT=0` 选择不使用 BuildKit。

请注意，[经典构建器已被弃用](#legacy-builder-for-linux-images)，因此自动回退和选择不使用 BuildKit 在未来版本中将不再可能。

### CentOS 7 和 RHEL 7 上的 Btrfs 存储驱动

**已删除版本：v23.0**

CentOS 和 RHEL 上的 `btrfs` 存储驱动由 CentOS 和 RHEL 作为技术预览提供，但自 [Red Hat Enterprise Linux 7.4 版本](https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/7/html/storage_administration_guide/ch-btrfs)以来已被弃用，并在 CentOS 8 和 RHEL 8 中删除。建议 CentOS 上 `btrfs` 存储驱动的用户迁移到不同的存储驱动，例如 `overlay2`，它现在是默认存储驱动。Docker 23.0 继续提供 `btrfs` 存储驱动以允许用户迁移到替代驱动程序。Docker 的下一个版本将不再提供此驱动。

### 对加密 TLS 私钥的支持

**已弃用版本：v20.10**

**已删除版本：v23.0**

对加密 TLS 私钥的使用已被弃用，并已被删除。Golang 已弃用对传统 PEM 加密的支持（如 [RFC 1423](https://datatracker.ietf.org/doc/html/rfc1423) 中指定的），因为它在设计上是不安全的（参见 [https://go-review.googlesource.com/c/go/+/264159](https://go-review.googlesource.com/c/go/+/264159)）。

此功能允许使用带有提供的密码的加密私钥，但并未提供额外的安全性，因为加密已知被破坏，并且密钥与密码一起位于文件系统中。建议用户解密私钥，并存储未加密的私钥以继续使用它。

### Kubernetes 堆栈和上下文支持

**已弃用版本：v20.10**

**已删除版本：v23.0**

随着 [Compose on Kubernetes](https://github.com/docker/compose-on-kubernetes) 的弃用，`stack` 和 `context` 命令中对 Kubernetes 的支持已从 CLI 中删除，与此功能相关的选项现在被忽略或可能产生错误。

从 `docker context` 子命令中删除了以下命令行标志：

- `--default-stack-orchestrator` - swarm 现在是堆栈的唯一（和默认）编排器。
- `--kubernetes` - Kubernetes 端点不能再存储在 `docker context` 中。
- `--kubeconfig` - 不再支持将上下文导出为 kubeconfig 文件。

`docker context inspect` 子命令产生的输出不再包含新上下文的 `StackOrchestrator` 和 `Kubernetes` 端点信息。

从 `docker stack` 子命令中删除了以下命令行标志：

- `--kubeconfig` - 不再支持使用 kubeconfig 文件作为上下文。
- `--namespace` - 不再支持为堆栈配置 Kubernetes 命名空间。
- `--orchestrator` - swarm 现在是堆栈的唯一（和默认）编排器。

`DOCKER_STACK_ORCHESTRATOR`、`DOCKER_ORCHESTRATOR` 和 `KUBECONFIG` 环境变量以及 `~/.docker/config.json` CLI 配置文件中的 `stackOrchestrator` 选项不再使用，并被忽略。

### 从不合规的镜像仓库拉取镜像

**已弃用版本：v20.10**

**已删除版本：v28.2**

Docker Engine v20.10 及更高版本包括优化，以验证本地镜像缓存中的镜像在拉取之前是否需要更新，防止 Docker Engine 进行不必要的 API 请求。这些优化要求容器镜像仓库符合[开放容器倡议分发规范](https://github.com/opencontainers/distribution-spec)。

虽然大多数仓库都符合规范，但我们遇到一些仓库不合规，导致 `docker pull` 失败。

作为临时解决方案，Docker Engine v20.10 添加了一个回退机制，允许在使用不合规仓库时 `docker pull` 可以正常工作。在这种情况下会打印一条警告消息：

    WARNING Failed to pull manifest by the resolved digest. This registry does not
            appear to conform to the distribution registry specification; falling back to
            pull by tag. This fallback is DEPRECATED, and will be removed in a future
            release.

添加回退是为了允许用户将其镜像迁移到合规的仓库，或者让这些仓库变得合规。

GitHub 弃用了传统的 `docker.pkg.github.com` 仓库，并于 [2025 年 2 月 24 日关闭](https://github.blog/changelog/2025-01-23-legacy-docker-registry-closing-down/)，转而使用 GitHub Container Registry（GHCR，ghcr.io），使此回退不再需要。

### Windows 上的 Linux 容器（LCOW）（实验性）

**已弃用版本：v20.10**

**已删除版本：v23.0**

在 Windows 上运行 Linux 容器（LCOW）的实验性功能在 Docker 17.09 中作为技术预览引入。虽然在引入后进行了许多增强，但该功能从未达到完整性，现在已停止开发，转而在 WSL2 中本机运行 Linux 上的 Docker。

希望在 Windows 主机上运行 Linux 工作负载的开发人员建议使用[带有 WSL2 的 Docker Desktop](https://docs.docker.com/docker-for-windows/wsl/)。

### cgroups v1 的 BLKIO 权重选项

**已弃用版本：v20.10**

在使用 cgroups v1 时，指定 blkio 权重（`docker run --blkio-weight` 和 `docker run --blkio-weight-device`）现在被标记为已弃用，因为相应的功能在 [Linux 内核 v5.0 及更高版本中被删除](https://github.com/torvalds/linux/commit/f382fb0bcef4c37dc049e9f6963e3baf204d815c)。
使用 cgroups v2 时，`--blkio-weight` 选项使用 [`io.weight`](https://github.com/torvalds/linux/blob/v5.0/Documentation/admin-guide/cgroup-v2.rst#io) 实现。

### 内核内存限制

**已弃用版本：v20.10**

**已删除版本：v23.0**

不再支持指定内核内存限制（`docker run --kernel-memory`），因为 [Linux 内核在 v5.4 中弃用了 `kmem.limit_in_bytes`](https://github.com/torvalds/linux/commit/0158115f702b0ba208ab0b5adf44cae99b3ebcc7)。
OCI 运行时规范现在将此选项标记为["不推荐"](https://github.com/opencontainers/runtime-spec/pull/1093)，并且 OCI 运行时（如 `runc`）不再支持此选项。

Docker API 不再处理内核内存字段，Docker CLI v29.0 删除了 `--kernel-memory` 选项。

### 使用外部键值存储的经典 Swarm 和 overlay 网络

**已弃用版本：v20.10**

**已删除版本：v23.0**

独立（"经典"）Swarm 已被弃用，随之而来的是使用外部键值存储的 overlay 网络的使用。相应的 `--cluster-advertise`、`--cluster-store` 和 `--cluster-store-opt` 守护进程选项已被删除。

### 对传统 `~/.dockercfg` 认证配置文件的支持

**已弃用版本：v20.10**

**已删除版本：v23.0**

Docker CLI v1.7.0 之前使用 `~/.dockercfg` 文件在向仓库认证后存储凭据（`docker login`）。Docker v1.7.0 用新的 CLI 配置文件替换了此文件，位于 `~/.docker/config.json`。在实现新配置文件时，旧文件（和文件格式）作为回退保留，以帮助现有用户迁移到新文件。

鉴于旧文件格式鼓励不安全的凭据存储（凭据未加密存储），并且自 Docker v1.7.0 以来没有版本的 CLI 创建此文件，对此文件及其格式的支持已被删除。

### 实验性 CLI 功能的配置选项

**已弃用版本：v19.03**

**已删除版本：v23.0**

`DOCKER_CLI_EXPERIMENTAL` 环境变量和 CLI 配置文件中相应的 `experimental` 字段已被弃用。实验性功能默认启用，这些配置选项不再有效。

从 v23.0 开始，Docker CLI 在 `docker version` 的输出中不再为客户端打印 `Experimental`，该字段已从 JSON 格式中删除。

### CLI 插件支持

**已弃用版本：v20.10**

CLI 插件 API 现在被标记为已弃用。

### Dockerfile 传统 `ENV name value` 语法

**已弃用版本：v20.10**

Dockerfile `ENV` 指令允许使用 `ENV name=value` 或 `ENV name value` 设置值。后者（`ENV name value`）形式可能会产生歧义，例如，以下定义了一个 env 变量（`ONE`），其值为 `"TWO= THREE=world"`，但可能意图设置三个 env 变量：

```dockerfile
ENV ONE TWO= THREE=world
```

这种格式也不允许在 Dockerfile 中的单个 `ENV` 行中设置多个环境变量。

不鼓励使用 `ENV name value` 语法，并可能在未来版本中删除。鼓励用户将其 Dockerfiles 更新为使用 `ENV name=value` 语法，例如：

```dockerfile
ENV ONE="" TWO="" THREE="world"
```

### `docker build --stream` 标志（实验性）

**已弃用版本：v20.10**

**已删除版本：v20.10**

Docker v17.07 在 `docker build` 上引入了实验性 `--stream` 标志，它允许将构建上下文增量发送到守护进程，而不是无条件发送整个构建上下文。

此功能已作为 BuildKit 的一部分重新实现，默认使用流式传输，使用经典构建器时将忽略 `--stream` 选项，但会打印弃用警告。

希望使用此功能的用户建议通过设置 `DOCKER_BUILDKIT=1` 环境变量或通过守护进程或 CLI 配置文件启用 BuildKit。

### `fluentd-async-connect` 日志选项

**已弃用版本：v20.10**

**已删除版本：v28.0**

fluentd 日志驱动的 `--log-opt fluentd-async-connect` 选项[已弃用，改为使用 `--log-opt fluentd-async`](https://github.com/moby/moby/pull/39086)。
如果使用旧选项，守护进程日志中会记录弃用消息：

```console
fluent#New: AsyncConnect is now deprecated, use Async instead
```

鼓励用户今后使用 `fluentd-async` 选项，因为对旧选项的支持已被删除。

### 使用镜像清单 v2 schema 1 推送和拉取

**已弃用版本：v19.03**

**默认禁用版本：v26.0**

**已删除版本：v28.2**

镜像清单 [v2 schema 1](https://distribution.github.io/distribution/spec/deprecated-schema-v1/) 和"Docker Image v1"格式已被弃用，改用 [v2 schema 2](https://distribution.github.io/distribution/spec/manifest-v2-2/) 和 [OCI 镜像规范](https://github.com/opencontainers/image-spec/tree/v1.1.0)格式。

不应再使用这些传统格式，建议用户将镜像更新为使用当前格式，或升级到更当前的镜像。从 Docker v26.0 开始，默认情况下禁用拉取这些镜像，并且在 v28.2 中已删除支持。现在尝试拉取传统镜像会产生错误：

```console
$ docker pull ubuntu:10.04
Error response from daemon:
Docker Image Format v1 and Docker Image manifest version 2, schema 1 support has been removed.
Suggest the author of docker.io/library/ubuntu:10.04 to upgrade the image to the OCI Format or Docker Image manifest v2, schema 2.
More information at https://docs.docker.com/go/deprecated-image-specs/
```

### `docker engine` 子命令

**已弃用版本：v19.03**

**已删除版本：v20.10**

`docker engine activate`、`docker engine check` 和 `docker engine update` 提供了一种替代安装方法，使用基于镜像的 Docker Engine 分发将 Docker Community 引擎升级到 Docker Enterprise。

此功能仅在 Linux 上可用，并且仅在本地节点上执行时可用。鉴于此功能的限制，以及该功能未得到广泛采用，`docker engine` 子命令将被删除，转而通过标准包管理器安装。

### 顶级 `docker deploy` 子命令（实验性）

**已弃用版本：v19.03**

**已删除版本：v20.10**

顶级 `docker deploy` 命令（使用"Docker Application Bundle"（.dab）文件格式）在 Docker 1.13 / 17.03 中作为实验性功能引入，但被 `docker stack deploy` 子命令对 Docker Compose 文件的支持所取代。

### 使用"dab"文件的 `docker stack deploy`（实验性）

**已弃用版本：v19.03**

**已删除版本：v20.10**

由于没有对此功能进行开发，并且没有主动使用该文件格式，对 DAB 文件格式和顶级 `docker deploy` 命令（在 19.03 中默认隐藏）的支持将被删除，转而使用 compose 文件的 `docker stack deploy`。

### 对 `overlay2.override_kernel_check` 存储选项的支持

**已弃用版本：v19.03**

**已删除版本：v24.0**

此守护进程配置选项禁用了用于检测内核是否支持具有多个下层目录的 OverlayFS 的 Linux 内核版本检查，这是 overlay2 存储驱动所需的。从 Docker v19.03.7 开始，检测得到了改进，不再依赖于内核_版本_，因此不再使用此选项。

### AuFS 存储驱动

**已弃用版本：v19.03**

**已删除版本：v24.0**

`aufs` 存储驱动已被弃用，改用 `overlay2`，并已在 Docker Engine v24.0 中删除。`aufs` 存储驱动的用户必须在升级到 Docker Engine v24.0 之前迁移到不同的存储驱动，例如 `overlay2`。

`aufs` 存储驱动便利了在不支持 OverlayFS 的发行版上运行 Docker，例如 Ubuntu 14.04 LTS，它最初随附 3.14 内核。

现在 Ubuntu 14.04 不再是 Docker 的受支持发行版，并且 `overlay2` 对所有受支持的发行版都可用（因为它们都在内核 4.x 上，或者已经回移了多个下层目录的支持），没有理由继续维护 `aufs` 存储驱动。

### 传统 overlay 存储驱动

**已弃用版本：v18.09**

**已删除版本：v24.0**

`overlay` 存储驱动已被弃用，改用 `overlay2` 存储驱动，它具有 `overlay` 的所有优点，而没有其限制（过度的 inode 消耗）。传统的 `overlay` 存储驱动已在 Docker Engine v24.0 中删除。`overlay` 存储驱动的用户应在升级到 Docker Engine v24.0 之前迁移到 `overlay2` 存储驱动。

传统的 `overlay` 存储驱动允许在早于 v4.x 的内核上使用基于 overlayFS 的文件系统。现在所有受支持的发行版都能够运行 `overlay2`（因为它们都在内核 4.x 上，或者已经回移了多个下层目录的支持），没有理由继续维护 `overlay` 存储驱动。

### Device mapper 存储驱动

**已弃用版本：v18.09**

**默认禁用版本：v23.0**

**已删除版本：v25.0**

`devicemapper` 存储驱动已被弃用，改用 `overlay2`，并已在 Docker Engine v25.0 中删除。`devicemapper` 存储驱动的用户必须在升级到 Docker Engine v25.0 之前迁移到不同的存储驱动，例如 `overlay2`。

`devicemapper` 存储驱动便利了在不支持其他存储驱动（例如 overlay2 或 btrfs）的较旧（3.x）内核上运行 Docker。

现在所有受支持的发行版都添加了对 `overlay2` 的支持（因为它们都在内核 4.x 上，或者已经回移了多个下层目录的支持），没有理由继续维护 `devicemapper` 存储驱动。

### 在 engine 标签中使用保留的命名空间

**已弃用版本：v18.06**

**已删除版本：v20.10**

engine 标签中的命名空间 `com.docker.*`、`io.docker.*` 和 `org.dockerproject.*` 一直被记录为保留，但从未强制执行。

现在使用这些命名空间将在引擎日志中引发警告以阻止其使用，并在 v20.10 及更高版本中将出错。

### `--disable-legacy-registry` 守护进程覆盖选项

**已禁用版本：v17.12**

**已删除版本：v19.03**

`--disable-legacy-registry` 标志在 Docker 17.12 中被禁用，使用时将打印错误。为了打印此错误，标志本身仍然存在，但是隐藏的。该标志已在 Docker 19.03 中删除。

### 与 V1 仓库交互

**默认禁用版本：v17.06**

**已删除版本：v17.12**

版本 1.8.3 添加了一个标志（`--disable-legacy-registry=false`），它阻止 Docker 守护进程对 v1 仓库执行 `pull`、`push` 和 `login` 操作。尽管默认启用，但这表明了弃用 v1 协议的意图。

对公共仓库的 v1 协议的支持在 1.13 中被删除。任何使用 v1 的镜像配置都应更新为使用 [v2 仓库镜像](https://docs.docker.com/registry/recipes/mirror/)。

从 Docker 17.12 开始，对 V1 仓库的支持已被删除，`--disable-legacy-registry` 标志不能再使用，并且当设置时 `dockerd` 将无法启动。

### 异步 `service create` 和 `service update` 作为默认值

**已弃用版本：v17.05**

**默认禁用版本：[v17.10](https://github.com/docker/docker-ce/releases/tag/v17.10.0-ce)**

Docker 17.05 添加了一个可选的 `--detach=false` 选项，使 `docker service create` 和 `docker service update` 同步工作。此选项将在 Docker 17.10 中默认启用，此时可以使用 `--detach` 标志来使用以前的（异步）行为。

在 Docker 17.10 中，此选项的默认值也将相应更改为 `docker service rollback` 和 `docker service scale`。

### `dockerd` 上的 `-g` 和 `--graph` 标志

**已弃用版本：v17.05**

**已删除版本：v23.0**

`dockerd` 或 `docker daemon` 命令的 `-g` 或 `--graph` 标志用于指示存储持久数据和资源配置的目录，已被更具描述性的 `--data-root` 标志替换。这些标志在 v17.05 中已被弃用和隐藏，在 v23.0 中被删除。

### NetworkSettings 中的顶级网络属性

**已弃用版本：[v1.13.0](https://github.com/docker/docker/releases/tag/v1.13.0)**

**计划删除版本：v17.12**

在检查容器时，`NetworkSettings` 包含有关默认（"bridge"）网络的顶级信息；

`EndpointID`、`Gateway`、`GlobalIPv6Address`、`GlobalIPv6PrefixLen`、`IPAddress`、`IPPrefixLen`、`IPv6Gateway` 和 `MacAddress`。

这些属性已被弃用，改为 `NetworkSettings.Networks` 中的每个网络属性。这些属性已经在 Docker 1.9 中被"弃用"，但为了向后兼容性而保留。

有关更多信息，请参阅 [#17538](https://github.com/docker/docker/pull/17538)。

### `/images/json` 端点的 `filter` 选项

**已弃用版本：[v1.13.0](https://github.com/docker/docker/releases/tag/v1.13.0)**

**已删除版本：v20.10**

通过引用（名称或名称:标签）过滤镜像列表的 `filter` 选项现在实现为常规过滤器，名为 `reference`。

### `repository:shortid` 镜像引用

**已弃用版本：[v1.13.0](https://github.com/docker/docker/releases/tag/v1.13.0)**

**已删除版本：v17.12**

引用镜像的 `repository:shortid` 语法很少使用，与标签引用冲突，并且可能与摘要引用混淆。

在 Docker 17.12 中删除了对 `repository:shortid` 表示法引用镜像的支持。

### `docker daemon` 子命令

**已弃用版本：[v1.13.0](https://github.com/docker/docker/releases/tag/v1.13.0)**

**已删除版本：v17.12**

守护进程已移至单独的二进制文件（`dockerd`），应改为使用它。

### engine 标签中具有冲突值的重复键

**已弃用版本：[v1.13.0](https://github.com/docker/docker/releases/tag/v1.13.0)**

**已删除版本：v17.12**

当设置具有冲突值的重复键时，将产生错误，守护进程将无法启动。

### Dockerfile 中的 `MAINTAINER`

**已弃用版本：[v1.13.0](https://github.com/docker/docker/releases/tag/v1.13.0)**

`MAINTAINER` 是 `LABEL` 的一个早期非常有限的形式，应该使用 `LABEL` 代替。

### 不带版本的 API 调用

**已弃用版本：[v1.13.0](https://github.com/docker/docker/releases/tag/v1.13.0)**

**计划删除版本：v17.12**

应该为所有 API 调用提供 API 版本，以确保与未来 Engine 版本的兼容性。例如，不应只请求 URL `/containers/json`，现在必须请求 `/v1.25/containers/json`。

### overlay/overlay2 的后端文件系统不支持 `d_type`

**已弃用版本：[v1.13.0](https://github.com/docker/docker/releases/tag/v1.13.0)**

**已删除版本：v17.12**

如果后端文件系统不支持 `d_type`，overlay 和 overlay2 存储驱动将无法按预期工作。例如，如果使用 `ftype=0` 选项格式化 XFS，则不支持 `d_type`。

对这些设置的支持已被删除，当尝试在不支持 `d_type` 的后端文件系统上使用 `overlay2` 或 `overlay` 存储驱动时，Docker v23.0 及更高版本现在无法启动。

有关详细信息，请参阅 [#27358](https://github.com/docker/docker/issues/27358)。

### `docker search` 的 `--automated` 和 `--stars` 标志

**已弃用版本：[v1.12.0](https://github.com/docker/docker/releases/tag/v1.12.0)**

**已删除版本：v20.10**

`docker search --automated` 和 `docker search --stars` 选项已被弃用。
改用 `docker search --filter=is-automated=<true|false>` 和 `docker search --filter=stars=...`。

### `--help` 的 `-h` 简写

**已弃用版本：[v1.12.0](https://github.com/docker/docker/releases/tag/v1.12.0)**

**计划删除版本：v17.09**

简写（`-h`）在 Linux 上不如 `--help` 常见，并且不能在所有子命令上使用（由于它与例如 `docker create` 上的 `-h` / `--hostname` 冲突）。因此，`-h` 简写未在子命令的"usage"输出中打印，也未记录，现在被标记为"已弃用"。

### `docker login` 的 `-e` 和 `--email` 标志

**已弃用版本：[v1.11.0](https://github.com/docker/docker/releases/tag/v1.11.0)**

**已删除版本：[v17.06](https://github.com/docker/docker-ce/releases/tag/v17.06.0-ce)**

如果给定的用户名不存在，`docker login` 不再自动向目标仓库注册帐户。由于此更改，电子邮件标志不再是必需的，并将被弃用。

### `docker run` 的 `--security-opt` 标志的分隔符（`:`）

**已弃用版本：[v1.11.0](https://github.com/docker/docker/releases/tag/v1.11.0)**

**计划删除版本：v17.06**

标志 `--security-opt` 不再使用冒号分隔符（`:`）来划分键和值，它使用等号（`=`）以与其他类似标志保持一致，例如 `--storage-opt`。

### 默认桥接网络上的链接

**已弃用版本：v1.10**
**计划删除版本：v30.0**

`docker create` 和 `docker run` 上的 `--link` 选项在未指定 `--network` 时使用时，在 v1.10 中被弃用，并将在未来版本中删除。应该改用自定义网络。Docker 29.6 在此选项用于默认桥接网络时添加了弃用警告。

请注意，当使用非默认网络时，仍然支持 `--link` 选项。

### API 中的模糊事件字段

**已弃用版本：[v1.10.0](https://github.com/docker/docker/releases/tag/v1.10.0)**

events API 中的字段 `ID`、`Status` 和 `From` 已被弃用，改为更丰富的结构。
有关新格式，请参阅 events API 文档。

### `docker tag` 的 `-f` 标志

**已弃用版本：[v1.10.0](https://github.com/docker/docker/releases/tag/v1.10.0)**

**已删除版本：[v1.12.0](https://github.com/docker/docker/releases/tag/v1.12.0)**

为了使各种 `docker` 命令的标记一致，`docker tag` 命令上的 `-f` 标志已被弃用。不再需要指定 `-f` 将标签从一个镜像移到另一个镜像。如果缺少 `-f` 标志且指定的标签已在使用中，`docker` 也不会生成错误。

### API 容器启动时的 HostConfig

**已弃用版本：[v1.10.0](https://github.com/docker/docker/releases/tag/v1.10.0)**

**已删除版本：[v1.12.0](https://github.com/docker/docker/releases/tag/v1.12.0)**

将 `HostConfig` 传递给 `POST /containers/{name}/start` 已被弃用，改为在容器创建时定义它（`POST /containers/create`）。

### `docker ps` 的 `--before` 和 `--since` 标志

**已弃用版本：[v1.10.0](https://github.com/docker/docker/releases/tag/v1.10.0)**

**已删除版本：[v1.12.0](https://github.com/docker/docker/releases/tag/v1.12.0)**

`docker ps --before` 和 `docker ps --since` 选项已被弃用。
改用 `docker ps --filter=before=...` 和 `docker ps --filter=since=...`。

### 驱动特定的日志标签

**已弃用版本：[v1.9.0](https://github.com/docker/docker/releases/tag/v1.9.0)**

**已删除版本：[v1.12.0](https://github.com/docker/docker/releases/tag/v1.12.0)**

日志标签现在以标准方式在不同的日志驱动程序中生成。
因此，驱动特定的日志标签选项 `syslog-tag`、`gelf-tag` 和 `fluentd-tag` 已被弃用，改为通用的 `tag` 选项。

```console
$ docker --log-driver=syslog --log-opt tag="{{.ImageName}}/{{.Name}}/{{.ID}}"
```

### Docker Content Trust `ENV` 密码变量名称更改

**已弃用版本：[v1.9.0](https://github.com/docker/docker/releases/tag/v1.9.0)**

**已删除版本：[v1.12.0](https://github.com/docker/docker/releases/tag/v1.12.0)**

从 1.9 开始，Docker Content Trust Offline 密钥已重命名为 Root 密钥，Tagging 密钥已重命名为 Repository 密钥。由于此重命名，我们也在更改相应的环境变量

- DOCKER_CONTENT_TRUST_OFFLINE_PASSPHRASE 现在命名为 DOCKER_CONTENT_TRUST_ROOT_PASSPHRASE
- DOCKER_CONTENT_TRUST_TAGGING_PASSPHRASE 现在命名为 DOCKER_CONTENT_TRUST_REPOSITORY_PASSPHRASE

### `/containers/(id or name)/copy` 端点

**已弃用版本：[v1.8.0](https://github.com/docker/docker/releases/tag/v1.8.0)**

**已删除版本：[v1.12.0](https://github.com/docker/docker/releases/tag/v1.12.0)**

端点 `/containers/(id or name)/copy` 已被弃用，改用 `/containers/(id or name)/archive`。

### LXC 内置执行驱动

**已弃用版本：[v1.8.0](https://github.com/docker/docker/releases/tag/v1.8.0)**

**已删除版本：[v1.10.0](https://github.com/docker/docker/releases/tag/v1.10.0)**

内置 LXC 执行驱动、lxc-conf 标志和 API 字段已被删除。

### 旧命令行选项

**已弃用版本：[v1.8.0](https://github.com/docker/docker/releases/tag/v1.8.0)**

**已删除版本：[v1.10.0](https://github.com/docker/docker/releases/tag/v1.10.0)**

标志 `-d` 和 `--daemon` 已被弃用。改用单独的 `dockerd` 二进制文件。

以下某些命令行选项的单破折号（`-opt`）变体已被弃用并替换为双破折号选项（`--opt`）：

- `docker attach -nostdin`
- `docker attach -sig-proxy`
- `docker build -no-cache`
- `docker build -rm`
- `docker commit -author`
- `docker commit -run`
- `docker events -since`
- `docker history -notrunc`
- `docker images -notrunc`
- `docker inspect -format`
- `docker ps -beforeId`
- `docker ps -notrunc`
- `docker ps -sinceId`
- `docker rm -link`
- `docker run -cidfile`
- `docker run -dns`
- `docker run -entrypoint`
- `docker run -expose`
- `docker run -link`
- `docker run -lxc-conf`
- `docker run -n`
- `docker run -privileged`
- `docker run -volumes-from`
- `docker search -notrunc`
- `docker search -stars`
- `docker search -t`
- `docker search -trusted`
- `docker tag -force`

以下双破折号选项已被弃用，没有替代品：

- `docker run --cpuset`
- `docker run --networking`
- `docker ps --since-id`
- `docker ps --before-id`
- `docker search --trusted`

**已弃用版本：[v1.5.0](https://github.com/docker/docker/releases/tag/v1.5.0)**

**已删除版本：[v1.12.0](https://github.com/docker/docker/releases/tag/v1.12.0)**

单破折号（`-help`）已被删除，改为双破折号 `--help`

### `dockerd` 的 `--api-enable-cors` 标志

**已弃用版本：[v1.6.0](https://github.com/docker/docker/releases/tag/v1.6.0)**

**已删除版本：[v17.09](https://github.com/docker/docker-ce/releases/tag/v17.09.0-ce)**

标志 `--api-enable-cors` 自 v1.6.0 起已被弃用。改用标志 `--api-cors-header`。

### `docker commit` 的 `--run` 标志

**已弃用版本：[v0.10.0](https://github.com/docker/docker/releases/tag/v0.10.0)**

**已删除版本：[v1.13.0](https://github.com/docker/docker/releases/tag/v1.13.0)**

`docker commit` 命令的标志 `--run`（及其短版本 `-run`）已被弃用，改为允许传递 `Dockerfile` 命令的 `--changes` 标志。

### `docker import` 的三参数形式

**已弃用版本：[v0.6.7](https://github.com/docker/docker/releases/tag/v0.6.7)**

**已删除版本：[v1.12.0](https://github.com/docker/docker/releases/tag/v1.12.0)**

`docker import` 命令格式 `file|URL|- [REPOSITORY [TAG]]` 自 2013 年 11 月起已被弃用。它不再受支持。
