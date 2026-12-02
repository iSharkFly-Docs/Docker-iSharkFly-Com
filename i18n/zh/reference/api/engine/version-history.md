---
title: Engine API 版本历史
description: Docker Engine API 更改的文档。
---

# Engine API 版本历史

<!-- 此文件在 moby/moby GitHub 仓库中维护
     位于 https://github.com/moby/moby/。对该仓库提出所有拉取请求。
     如果您在其他仓库中看到此文件，请将其视为只读文件，
     因为它会定期被权威文件覆盖。
     在其他仓库中包含对此文件编辑的拉取请求将被拒绝。
-->

## v1.57 API 更改

* `GET /events`：容器的 `die` 事件现在包含一个 `restarting` 属性，当容器将要重启时设置为 `"true"`，无论是由其重启策略还是正在进行的手动重启。当容器不会重启时省略该属性，包括守护进程关闭时。它宣布重启，但不保证重启：重启仍然可以被取消（例如通过停止容器）或无法再次启动容器。
* API 规范现在使用 OpenAPI 3.2.0 而不是 Swagger 2.0。生成的 Swagger 2.0 版本仍可供现有工具使用。

## v1.56 API 更改

* `GET /containers/json` 现在支持 `annotation` 过滤器，以通过注解过滤容器，可以按键（`annotation=key`）或按键和值（`annotation="key=value"`）过滤，类似于现有的 `label` 过滤器。
* `POST /containers/create` 现在支持 `HostConfig.Umask` 以设置 Unix 容器的初始 umask。设置后，守护进程会在容器入口点、exec 进程和健康检查的 OCI 进程配置中包含该值。省略时，应用运行时的默认行为。

## v1.55 API 更改

* `GET /images/{name}/attestations` 是一个新端点，返回附加到镜像的 in-toto 认证声明。`platform` 查询参数选择镜像变体（默认为守护进程的主机平台）；它被声明为可重复参数以实现向前兼容，但目前只接受一个值。`type` 查询参数可以重复以通过 in-toto 谓词类型 URI 过滤返回的声明；如果省略，则返回所有声明。`statement` 查询参数（默认 `false`）控制是否包含逐字声明正文；省略或为 `false` 时，每个条目仅包含描述符和谓词类型，不读取声明 blob。响应是 `AttestationStatement` 对象的 JSON 数组。
* `POST /containers/{id}/update` 现在通过 `BlkioWeightDevice`、`BlkioDeviceReadBps`、`BlkioDeviceWriteBps`、`BlkioDeviceReadIOps` 和 `BlkioDeviceWriteIOps` 字段支持每设备 blkio 资源设置。这些字段之前在请求模式中存在，但被守护进程忽略。省略字段或将其设置为 `null` 以保持当前每设备规则不变。将其设置为空数组以清除该资源类型的当前每设备规则。

## v1.54 API 更改

* `GET /images/json` 现在支持 `identity` 查询参数。设置后，响应包括清单摘要，并可能包括每个清单的 `Identity` 字段，其中包含受信任的身份和来源信息。
* `POST /networks/{id}/connect` 现在正确应用 `EndpointSettings` 中的 `MacAddress` 字段。此字段在 API v1.44 中添加，但之前被忽略。

## v1.53 API 更改

* `GET /info` 现在包含一个 `NRI` 字段。如果启用了节点资源接口（NRI），此字段包含描述它的信息。
* `GET /events` 现在在协商内容类型时也支持 [`application/jsonl`](https://jsonlines.org/)。
* `GET /images/{name}/json` 现在包含一个 `Identity` 字段，其中包含镜像的受信任身份和来源信息。
* 已弃用：`POST /grpc` 和 `POST /session` 端点已弃用，将在未来版本中删除。

## v1.52 API 更改

* `GET /images/{name}/get` 现在接受多个 `platform` 查询参数，以允许选择要保存的多平台镜像的哪些平台。
* `POST /images/load` 现在接受多个 `platform` 查询参数，以允许选择要加载的多平台镜像的哪些平台。
* `GET /events` 不再包括已弃用的 `status`、`id` 和 `from` 字段。这些字段在 API v1.22 中已删除，但仍包含在响应中。
* `GET /networks/{id}` 现在包含一个 `Status` 字段，提供有关分配给网络的子网的 IPAM 分配的统计信息。
* 已弃用：当调用 `POST /containers/{id}/start` 时，引擎会自动用空的 HostIP 和 HostPort 回填空的 `PortBindings` 列表。此行为现已弃用，`POST /containers/create` 会返回警告。未来的 API 版本将完全删除空的 `PortBindings` 列表。
* `GET /images/{name}/json` 现在在未设置时省略以下 `Config` 字段，以更紧密地与 [OCI 镜像规范](https://github.com/opencontainers/image-spec/blob/v1.1.1/specs-go/v1/config.go#L23-L62)的实现对齐：`Cmd`、`Entrypoint`、`Env`、`Labels`、`OnBuild`、`User`、`Volumes` 和 `WorkingDir`。
* `GET /images/{name}/json` 现在在值为空时省略以下字段：`Parent`、`Comment`、`DockerVersion`、`Author`。`Parent` 和 `DockerVersion` 字段由旧版构建器设置，使用 BuildKit 时不再设置。`Author` 字段通过 `MAINTAINER` Dockerfile 指令设置（该指令已弃用），`Comment` 字段是可选的，可能不会设置，具体取决于镜像的创建方式。
* `GET /container/{id}/json` 现在在值为空时省略 `Config.OnBuild`。
* `GET /containers/{id}/json`：`NetworkSettings` 不再返回已弃用的 `Bridge`、`HairpinMode`、`LinkLocalIPv6Address`、`LinkLocalIPv6PrefixLen`、`SecondaryIPAddresses`、`SecondaryIPv6Addresses`、`EndpointID`、`Gateway`、`GlobalIPv6Address`、`GlobalIPv6PrefixLen`、`IPAddress`、`IPPrefixLen`、`IPv6Gateway` 和 `MacAddress` 字段。这些字段在 API v1.21（docker v1.9.0）中已弃用，但为了向后兼容而保留。
* 从 `POST /containers/{id}/update` 和 `GET /containers/{id}/json` 端点中删除了 `KernelMemoryTCP` 字段，在 API 版本 `v1.52` 及更高版本中设置的任何值都将被忽略。旧版 API 版本仍接受此字段，但可能不起作用，具体取决于使用的内核版本和 OCI 运行时。
* 从 `GET /info` 端点中删除了 `KernelMemoryTCP` 字段。
* `GET /events` 支持内容类型协商，可以生成 `application/x-ndjson`（换行符分隔的 JSON 对象流）或 `application/json-seq`（RFC7464）。
* `POST /containers/create` 不再支持通过容器的 `Config.MacAddress` 字段配置容器范围的 MAC 地址。现在只能在连接到网络时通过端点设置配置容器的 MAC 地址。
* `GET /services` 现在作为 `Resource` 要求的一部分返回 `SwapBytes` 和 `MemorySwappiness` 字段。
* `GET /services/{id}` 现在作为 `Resource` 要求的一部分返回 `SwapBytes` 和 `MemorySwappiness` 字段。
* `POST /services/create` 现在接受 `SwapBytes` 和 `MemorySwappiness` 字段作为 `Resource` 要求的一部分。
* `POST /services/{id}/update` 现在接受 `SwapBytes` 和 `MemorySwappiness` 字段作为 `Resource` 要求的一部分。
* `GET /tasks` 现在作为 `Resource` 要求的一部分返回 `SwapBytes` 和 `MemorySwappiness` 字段。
* `GET /tasks/{id}` 现在作为 `Resource` 要求的一部分返回 `SwapBytes` 和 `MemorySwappiness` 字段。
* `GET /containers/{id}/stats` 现在返回 `os_type` 字段，以允许特定于平台的统计信息处理。
* `GET /system/df` 返回 `ImagesUsage`、`ContainersUsage`、`VolumesUsage` 和 `BuildCacheUsage` 字段，其中包含每种系统对象类型的简要系统磁盘使用数据。端点支持 `?verbose=1` 查询以返回详细的系统磁盘使用信息。
* 已弃用：`GET /system/df` 响应字段 `LayersSize`、`Images`、`Containers`、`Volumes` 和 `BuildCache` 已被删除，取而代之的是特定于类型的使用字段。API v1.52 返回旧字段和当前字段，以帮助现有集成过渡到新响应。如果使用 `verbose` 查询参数，则不会填充旧字段。从 API v1.53 开始，将不再返回旧字段。

## v1.51 API 更改

* `GET /images/json` 现在将所有镜像的 `Containers` 字段值设置为使用该镜像的容器数量。此字段之前始终为 -1。
* 已弃用：`GET /containers/{id}/json` 返回的 `NetworkSettings.Bridge` 字段已弃用，将在下一个 API 版本中删除。
* 已弃用：`POST /containers/{id}/update` 的 `KernelMemoryTCP` 字段以及 `GET /containers/{id}/json` 返回的该字段已弃用，将在下一个 API 版本中删除。
* 已弃用：`GET /info` 的 `KernelMemoryTCP` 字段已弃用，将在下一个 API 版本中删除。
* 已弃用：`GET /images/{name}/json` 返回的 `Parent` 和 `DockerVersion` 字段已弃用。这些字段由旧版构建器设置，使用 BuildKit 时不再设置。API 继续在设置时返回这些字段以提供信息，但不应依赖它们，因为一旦删除旧版构建器，它们将被省略。
* 已弃用：`GET /plugins` 和 `GET /images/{name}/json` 端点返回的 `Config.DockerVersion` 字段已弃用。该字段不再设置，为空时会被省略。

## v1.50 API 更改

* `GET /info` 现在包含一个 `DiscoveredDevices` 字段。这是一个 `DeviceInfo` 对象数组，每个对象提供有关设备驱动程序发现的设备的详细信息。目前仅支持 CDI 设备驱动程序。
* `DELETE /images/{name}` 现在支持 `platforms` 查询参数。它接受 JSON 编码的 OCI Platform 对象数组，允许选择要删除内容的特定平台。
* 已弃用：`GET /info` 响应中的 `BridgeNfIptables` 和 `BridgeNfIp6tables` 字段在 API v1.48 中已弃用，现在在 API v1.50 中被省略。
* 已弃用：`GET /images/{name}/json` 不再返回以下 `Config` 字段；`Hostname`、`Domainname`、`AttachStdin`、`AttachStdout`、`AttachStderr`、`Tty`、`OpenStdin`、`StdinOnce`、`Image`、`NetworkDisabled`（除非设置，否则已省略）、`MacAddress`（除非设置，否则已省略）、`StopTimeout`（除非设置，否则已省略）。这些额外的字段由于实现细节而包含在响应中，但不是镜像配置的一部分。这些字段在 API v1.46 中标记为已弃用，现在已省略。旧版本的 API 仍返回这些字段，但它们始终为空。

## v1.49 API 更改

* `GET /images/{name}/json` 现在支持 `platform` 参数（JSON 编码的 OCI Platform 类型），允许指定要检查的多平台镜像的平台。此选项与 `manifests` 选项互斥。
* `GET /info` 现在返回一个 `FirewallBackend`，包含有关守护进程防火墙配置的信息。
* 已弃用：`GET /info` 响应中 `RegistryConfig` 结构中的 `AllowNondistributableArtifactsCIDRs` 和 `AllowNondistributableArtifactsHostnames` 字段在 API v1.49 中被省略。
* 已弃用：`GET /info` 端点中的 `ContainerdCommit.Expected`、`RuncCommit.Expected` 和 `InitCommit.Expected` 字段在 API v1.48 中已弃用，现在在 API v1.49 中被省略。

## v1.48 API 更改

* 已弃用：返回 JSON 进度响应的端点（如 `POST /images/create`、`POST /images/{name}/push` 和 `POST /build`）的流式响应中的"error"和"progress"字段已弃用。这些字段分别在 API v1.4（docker v0.6.0）和 API v1.8（docker v0.7.1）中标记为已弃用，但仍然返回。这些字段在未来的 API 版本中将留空或省略。用户应改用 `errorDetail` 和 `progressDetail` 字段中的信息。
* 已弃用："allow-nondistributable-artifacts"守护进程配置已弃用并默认启用。`GET /info` 响应中 `RegistryConfig` 结构中的 `AllowNondistributableArtifactsCIDRs` 和 `AllowNondistributableArtifactsHostnames` 字段现在将始终为 `null`，并将在 API v1.49 中省略。
* 已弃用：`GET /info` 响应中的 `BridgeNfIptables` 和 `BridgeNfIp6tables` 字段现在将始终为 `false`，并将在 API v1.49 中省略。netfilter 模块现在按需加载，而不是在守护进程启动期间加载，使这些字段过时。
* 已弃用：`POST /build/prune` 的 `keep-storage` 查询参数已重命名为 `reserved-space`。`keep-storage` 支持将在 API v1.52 中删除。
* `GET /images/{name}/history` 现在支持 `platform` 参数（JSON 编码的 OCI Platform 类型），允许指定要显示历史记录的平台。
* `POST /images/{name}/load` 和 `GET /images/{name}/get` 现在支持 `platform` 参数（JSON 编码的 OCI Platform 类型），允许指定要加载/保存的平台。不传递此参数将导致加载/保存完整的多平台镜像。
* `POST /containers/create` 现在在响应中包含警告，当在通过 `Mounts` 定义的卷组合中设置容器范围的 `Config.VolumeDriver` 选项时，因为 `VolumeDriver` 选项对这些卷没有影响。此警告之前由 CLI 生成，但现在移至守护进程，以便其他客户端也可以获得此警告。
* `POST /containers/create` 现在支持类型为 `image` 的 `Mount`，用于在容器内挂载镜像。
* 已弃用：`GET /info` 端点中的 `ContainerdCommit.Expected`、`RuncCommit.Expected` 和 `InitCommit.Expected` 字段已弃用，将在 API v1.49 中省略。
* `HostConfig` 中的 `Sysctls`（顶级 `--sysctl` 设置）对于 `eth0` 不再迁移到 `DriverOpts`，如 v1.46 的更改中所述。
* `GET /images/json` 和 `GET /images/{name}/json` 响应现在包含 `Descriptor` 字段，其中包含镜像目标的 OCI 描述符。只有当守护进程提供多平台镜像存储时，才会填充新字段。警告：这是实验性的，可能随时更改而不保证任何向后兼容性。
* `GET /images/{name}/json` 响应现在将返回 `Manifests` 字段，包含有关镜像索引中包含的子清单的信息。这包括平台特定清单和构建认证等内容。只有当请求也将 `manifests` 查询参数设置为 `true` 时，才会填充新字段。这与 `GET /images/json` 端点中的行为相同。警告：这是实验性的，可能随时更改而不保证任何向后兼容性。
* `GET /containers/{name}/json` 现在返回一个 `ImageManifestDescriptor` 字段，包含用于创建容器的镜像的平台特定镜像清单的 OCI 描述符。只有当守护进程提供多平台镜像存储时，才会填充此字段。
* `POST /networks/create` 现在有一个 `EnableIPv4` 字段。将其设置为 `false` 会禁用网络的 IPv4 IPAM。只有当守护进程启用了实验性功能时，才能将其设置为 `false`。
* `GET /networks/{id}` 现在返回一个 `EnableIPv4` 字段，显示网络是否启用了 IPv4 IPAM。
* `POST /networks/{id}/connect` 和 `POST /containers/create` 现在在 `EndpointsConfig` 中接受 `GwPriority` 字段。此值用于确定哪个网络端点为容器提供默认网关。选择优先级最高的端点。如果多个端点具有相同的优先级，则按其网络名称按字典顺序对端点进行排序，并选择排序第一的端点。
* `GET /containers/json` 现在在每个网络端点的 `NetworkSettings` 中返回 `GwPriority` 字段。
* API 调试端点（`GET /debug/vars`、`GET /debug/pprof/`、`GET /debug/pprof/cmdline`、`GET /debug/pprof/profile`、`GET /debug/pprof/symbol`、`GET /debug/pprof/trace`、`GET /debug/pprof/{name}`）现在也可以通过版本化的 API 路径访问（`/v<API-version>/<endpoint>`）。
* `POST /build/prune` 将 `keep-storage` 重命名为 `reserved-space`，现在支持额外的修剪参数 `max-used-space` 和 `min-free-space`。
* `GET /containers/json` 现在返回一个 `ImageManifestDescriptor` 字段，与 `/containers/{name}/json` 中的相同字段匹配。只有当守护进程提供多平台镜像存储时，才会填充此字段。

## v1.47 API 更改

* `GET /images/json` 响应现在包含 `Manifests` 字段，其中包含有关镜像索引中包含的子清单的信息。这包括平台特定清单和构建认证等内容。只有当请求也将 `manifests` 查询参数设置为 `true` 时，才会填充新字段。警告：这是实验性的，可能随时更改而不保证任何向后兼容性。
* 当在启动守护进程时禁用 `bridge-nf-call-iptables` 或 `bridge-nf-call-ip6tables` 时，`GET /info` 不再包含警告。现在在需要时尝试加载 `br_netfilter` 模块，使这些警告不准确。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。

## v1.46 API 更改

* `GET /info` 现在包含一个 `Containerd` 字段，包含有关守护进程用于运行容器和插件的 containerd API 套接字位置和 containerd 命名空间的信息。
* `POST /containers/create` 字段 `NetworkingConfig.EndpointsConfig.DriverOpts` 和 `POST /networks/{id}/connect` 字段 `EndpointsConfig.DriverOpts` 现在支持标签 `com.docker.network.endpoint.sysctls` 以设置每个接口的 sysctls。该值是一个逗号分隔的 sysctl 赋值列表，接口名称必须是"IFNAME"。例如，要设置 `net.ipv4.config.eth0.log_martians=1`，使用 `net.ipv4.config.IFNAME.log_martians=1`。在 API 版本 1.46 及以下，`eth0` 的顶级 `--sysctl` 设置将在可能的情况下迁移到 `DriverOpts`。此自动迁移将在未来版本中删除。
* `GET /containers/json` 现在返回容器的注解。
* `POST /images/{name}/push` 现在支持 `platform` 参数（JSON 编码的 OCI Platform 类型），允许从多平台镜像中选择特定的平台清单。
* `POST /containers/create` 现在将 `Options` 作为 `HostConfig.Mounts.TmpfsOptions` 的一部分，以设置 tmpfs 挂载的选项。
* `POST /services/create` 现在将 `Options` 作为 `ContainerSpec.Mounts.TmpfsOptions` 的一部分，以设置 tmpfs 挂载的选项。
* `GET /events` 现在支持镜像 `create` 事件，当构建新镜像时发出，无论是否标记。

#### `GET /images/{name}/json` 响应中已弃用的配置字段

此端点返回的 `Config` 字段（用于"镜像检查"）返回不属于镜像配置且不属于 [Docker 镜像规范]和 [OCI 镜像规范]的额外字段。

这些额外的字段由于实现细节而包含在响应中，其中用于响应的 [api/types.ImageInspec] 类型使用 [container.Config] 类型。

[container.Config] 类型是镜像配置的超集，虽然镜像的 Config 用作从镜像创建的容器的_模板_，但额外的字段是在运行时设置的（从创建容器时传递的选项），而不是从镜像 Config 中获取。

这些字段从不设置（并且始终返回类型的默认值），但在响应中留空时不会省略。由于这些字段不打算成为镜像配置响应的一部分，因此它们已弃用，并将从 API 中删除。

以下字段目前包含在 API 响应中，但不是底层镜像配置的一部分，并且已弃用：

- `Hostname`
- `Domainname`
- `AttachStdin`
- `AttachStdout`
- `AttachStderr`
- `Tty`
- `OpenStdin`
- `StdinOnce`
- `Image`
- `NetworkDisabled`（除非设置，否则已省略）
- `MacAddress`（除非设置，否则已省略）
- `StopTimeout`（除非设置，否则已省略）

[Docker 镜像规范]: https://github.com/moby/docker-image-spec/blob/v1.3.1/specs-go/v1/image.go#L19-L32
[OCI 镜像规范]: https://github.com/opencontainers/image-spec/blob/v1.1.0/specs-go/v1/config.go#L24-L62
[api/types.ImageInspec]: https://github.com/moby/moby/blob/v26.1.4/api/types/types.go#L87-L104
[container.Config]: https://github.com/moby/moby/blob/v26.1.4/api/types/container/config.go#L47-L82

* `POST /services/create` 和 `POST /services/{id}/update` 现在支持 OomScoreAdj

## v1.45 API 更改

* `POST /containers/create` 现在支持 `VolumeOptions.Subpath`，允许挂载命名卷的子路径。
* `POST /images/search` 将始终为 `is-automated` 字段假定 `false` 值。因此，搜索 `is-automated=true` 将不返回任何结果，而 `is-automated=false` 将是无操作。
* `GET /images/{name}/json` 不再包含 `Container` 和 `ContainerConfig` 字段。要访问镜像配置，请改用 `Config` 字段。
* 调用 `GET /containers/{name:.*}/json` 返回的 `Aliases` 字段不再包含短容器 ID，而是将准确反映最初提交给 `POST /containers/create` 端点的值。需要短容器 ID 时，现在应使用新引入的 `DNSNames`。

## v1.44 API 更改

* `GET /images/json` 现在接受 `until` 过滤器。这接受时间戳并列出在此之前创建的所有镜像。`<timestamp>` 可以是 Unix 时间戳、日期格式的时间戳或相对于守护进程机器时间计算的 Go 持续时间字符串（例如 `10m`、`1h30m`）。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。
* `GET /images/{name}/json`、`GET /images/json` 和 `GET /system/df` 响应中的 `VirtualSize` 字段现在被省略。请改用 `Size` 字段，它包含相同的信息。
* 已弃用：`GET /images/search` 响应中的 `is_automated` 字段已弃用，将来将始终设置为 false，因为 Docker Hub 正在弃用其搜索 API 中的 `is_automated` 字段。弃用未版本化，适用于所有 API 版本。
* 已弃用：`GET /images/search` 端点的 `is-automated` 过滤器。Docker Hub 的搜索 API 已弃用 `is_automated` 字段。因此，搜索 `is-automated=true` 将不返回任何结果。弃用未版本化，适用于所有 API 版本。
* 在内核 >= 5.12 上，只读绑定挂载现在以递归只读方式制作，使用支持该功能的运行时。`POST /containers/create`、`GET /containers/{id}/json` 和 `GET /containers/json` 现在支持 `BindOptions.ReadOnlyNonRecursive` 和 `BindOptions.ReadOnlyForceRecursive` 以自定义行为。
* `POST /containers/create` 现在接受 `HealthConfig.StartInterval` 以在启动期间设置健康检查的间隔。
* `GET /info` 现在包含一个 `CDISpecDirs` 字段，指示配置的 CDI 规范目录。应用设置的使用需要守护进程启用实验性功能，对于非实验性守护进程，始终返回空列表。
* `POST /networks/create` 现在在 `IPAMConfig` 具有无效值时返回 400。请注意，此更改是_未版本化的_，并应用于支持版本 1.44 的守护进程上的所有 API 版本。
* `POST /networks/create` 使用重复名称现在系统地失败。因此，`CheckDuplicate` 字段现已弃用。请注意，此更改是_未版本化的_，并应用于支持版本 1.44 的守护进程上的所有 API 版本。
* `POST /containers/create` 现在在 `NetworkingConfig.EndpointSettings` 中接受多个 `EndpointSettings`。
* `POST /containers/create` 和 `POST /networks/{id}/connect` 现在将捕获之前仅在 `POST /containers/{id}/start` 期间返回的验证错误。这些端点还将返回它们发现的完整验证错误集，而不是仅返回第一个错误。请注意，此更改是_未版本化的_，适用于所有 API 版本。
* `POST /services/create` 和 `POST /services/{id}/update` 现在在 `ContainerSpec.Privileges` 对象中接受 `Seccomp` 和 `AppArmor` 字段。这允许在 Swarm 服务中进行一些 Seccomp 和 AppArmor 配置。
* 在 `POST /containers/create` 上向 `NetworkSettings.EndpointSettings` 添加了一个新的端点特定 `MacAddress` 字段，以及在 `POST /networks/{id}/connect` 上向 `EndpointConfig` 添加。`POST /containers/create` 上 `Config` 中的容器范围 `MacAddress` 字段现已弃用。
* `POST /services/create` 和 `POST /services/{id}/update` 请求中的 `Networks` 字段现已弃用。您应该改用 `TaskTemplate.Networks` 字段。
* `GET /images/{name}/json` 响应中的 `Container` 和 `ContainerConfig` 字段已弃用，将不再包含在 API v1.45 中。
* `GET /info` 现在在 `Runtimes` 中包含 `status` 属性。
* 一个名为 `DNSNames` 的新字段已添加到 `GET /containers/{name:.*}/json`，包含容器在特定网络上采用的所有非完全限定的 DNS 名称。
* 在 v1.44 和更早版本中调用 `GET /containers/{name:.*}/json` 返回的 `Aliases` 字段包含短容器 ID。这将在下一个 API 版本 v1.45 中更改。从该 API 版本开始，将从 `Aliases` 字段中删除此特定值，以便此字段将准确反映最初提交给 `POST /containers/create` 端点的值。需要短容器 ID 时，现在应使用新引入的 `DNSNames`。
* 调用 `GET /containers/{id}/json` 时 `NetworkSettings` 中可用的字段 `HairpinMode`、`LinkLocalIPv6Address`、`LinkLocalIPv6PrefixLen`、`SecondaryIPAddresses`、`SecondaryIPv6Addresses` 已弃用，将在未来版本中删除。您应该改在 `NetworkSettings.Networks` 中查找默认网络。
* `GET /images/{id}/json` 在镜像配置中缺少 `Created` 字段时省略 `Created` 字段（之前是 `0001-01-01T00:00:00Z`）。

## v1.43 API 更改

* `POST /containers/create` 现在接受 `Annotations` 作为 `HostConfig` 的一部分。可用于将任意元数据附加到容器，当容器启动时也会传递给运行时。
* `GET /images/json` 对于未标记的镜像，不再在 `RepoTags` 和 `RepoDigests` 中包含硬编码的 `<none>:<none>` 和 `<none>@<none>`。在这种情况下，将生成空数组。
* `GET /images/{name}/json`、`GET /images/json` 和 `GET /system/df` 响应中的 `VirtualSize` 字段已弃用，将不再包含在 API v1.44 中。请改用 `Size` 字段，它包含相同的信息。
* `GET /info` 现在在全局启用此选项时在 `SecurityOptions` 字符串列表中包含 `no-new-privileges`。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。

## v1.42 API 更改

* 从 `GET /system/df` 端点中删除了 `BuilderSize` 字段。此字段在 API 1.31 中作为实验性功能的一部分引入，自 API 1.40 以来不再使用。请改用 `BuildCache` 字段来跟踪构建器组件使用的存储。
* `POST /containers/{id}/stop` 和 `POST /containers/{id}/restart` 现在接受 `signal` 查询参数，允许覆盖容器的默认停止信号。
* `GET /images/json` 现在接受查询参数 `shared-size`。设置为 `true` 时，返回的镜像将包括 `SharedSize`，它提供与系统上存在的其他镜像共享的磁盘大小。
* `GET /system/df` 现在接受查询参数 `type`。设置后，仅计算并返回指定对象类型的数据。可以多次指定该参数以选择多个对象类型。支持的值为：`container`、`image`、`volume`、`build-cache`。
* `GET /system/df` 现在可以并发使用。如果在处理先前请求时发出请求，则请求将接收已运行计算的结果（一旦完成）。以前，在这种情况下会返回错误（`a disk usage operation is already running`）。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。
* `POST /images/create` 现在在使用 `fromSrc` 选项从存档导入镜像时支持通过 `platform` 查询参数传递的操作系统和架构。以前，仅使用操作系统，而忽略架构。如果未设置 `platform` 选项，则使用主机的操作系统和架构作为默认值。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。
* `POST /containers/{id}/wait` 端点现在在提供无效 `condition` 时返回 `400` 状态码（在 API 1.30 及更高版本上）。
* 从 `POST /containers/create` 和 `POST /containers/{id}/update` 端点中删除了 `KernelMemory` 字段，在 API 版本 `v1.42` 及更高版本中设置的任何值都将被忽略。旧版 API 版本仍接受此字段，但可能不起作用，具体取决于使用的内核版本和 OCI 运行时。
* 如果未设置 `KernelMemory` 和 `KernelMemoryTCP`，`GET /containers/{id}/json` 现在会省略它们。
* 如果主机或主机配置不支持 `KernelMemory` 和 `KernelMemoryTCP`（如果使用 cgroups v2），`GET /info` 现在会省略它们。
* `GET /_ping` 和 `HEAD /_ping` 现在默认返回 `Builder-Version`。此标头包含要使用的默认构建器，这是守护进程通告的建议。但是，由客户端选择使用哪个构建器。

  Linux 上的默认值是版本"2"（BuildKit），但守护进程可以配置为推荐版本"1"（经典构建器）。Windows 尚不支持本机 Windows 镜像的 BuildKit，并使用"1"（经典构建器）作为默认值。

  此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。
* `GET /_ping` 和 `HEAD /_ping` 现在返回一个 `Swarm` 标头，允许客户端检测守护进程上是否启用了 Swarm，而无需调用其他端点。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。客户端必须将此标头视为"可选"，如果标头不存在，则回退到使用其他端点获取此信息。

  `Swarm` 标头可以包含以下值之一：

    - "inactive"
    - "pending"
    - "error"
    - "locked"
    - "active/worker"
    - "active/manager"
* Windows 容器的 `POST /containers/create` 现在在 `HostConfig.Resources.Devices.PathOnHost` 中接受新语法。除了现有的 `class/<GUID>` 语法外，现在还识别 `<IDType>://<ID>`。对特定 `<IDType>` 值的支持取决于底层实现和 Windows 版本。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。
* `GET /containers/{id}/attach`、`GET /exec/{id}/start`、`GET /containers/{id}/logs`、`GET /services/{id}/logs` 和 `GET /tasks/{id}/logs` 现在在将多路复用的 stdout/stderr 流发送到客户端时将 Content-Type 标头设置为 `application/vnd.docker.multiplexed-stream`，否则设置为 `application/vnd.docker.raw-stream`。
* `POST /volumes/create` 现在接受一个新的 `ClusterVolumeSpec` 来创建集群卷（CNI）。只有当守护进程是 Swarm 管理器时，才能使用此选项。创建时的 Volume 响应还可以包含一个 `ClusterVolume` 字段，其中包含有关创建的卷的信息。
* `GET /system/df` 返回的 `BuildCache.Parent` 字段已弃用，现在被省略。v1.42 之前的 API 版本继续包含此字段。
* `GET /system/df` 现在包含一个新的 `Parents` 字段，用于"build-cache"记录，其中包含构建缓存记录的父 ID 列表。
* `GET /volumes/{name}`、`GET /volumes` 和 `GET /system/df` 返回的卷信息现在可以包含一个 `ClusterVolume`，如果卷是集群卷（需要守护进程是 Swarm 管理器）。
* `Volume` 类型，由 `Added new` `ClusterVolume` 字段返回
* 添加了一个新的 `PUT /volumes{name}` 端点来更新集群卷（CNI）。只有当守护进程是 Swarm 管理器时，才支持集群卷。
* `GET /containers/{name}/attach/ws` 端点现在接受 `stdin`、`stdout` 和 `stderr` 查询参数以仅附加到配置的流。

  注意：这些参数之前在旧版 API 版本中记录，但实际上不受支持。v1.42 之前的 API 版本继续忽略这些参数，默认附加到所有流。要保留 v1.42 之前的行为，请设置所有三个查询参数（`?stdin=1,stdout=1,stderr=1`）。
* Linux 上的 `POST /containers/create` 现在遵守 `HostConfig.ConsoleSize` 属性。容器立即以所需的终端大小创建，客户端不再需要自己设置所需的大小。
* `POST /containers/create` 允许为要创建的主机路径设置 `CreateMountpoint`（如果缺少）。这使其与 `Binds` 保持一致
* 如果使用非匹配的挂载类型设置了 BindOptions|VolumeOptions|TmpfsOptions，`POST /containers/create` 会拒绝请求。
* `POST /containers/{id}/exec` 现在接受一个可选的 `ConsoleSize` 参数。它允许在创建执行进程时立即设置执行进程的控制台大小。
* `POST /volumes/prune` 现在默认只会修剪"匿名"卷（未给出名称的卷）。可以将新的过滤器参数 `all` 设置为真值（`true`、`1`）以获得旧行为。

## v1.41 API 更改

* `GET /events` 现在在修剪资源完成后返回 `prune` 事件。为 `container`、`network`、`volume`、`image` 和 `builder` 返回修剪事件，并具有 `reclaimed` 属性，指示回收的空间量（以字节为单位）。
* `GET /info` 现在返回一个 `CgroupVersion` 字段，包含 cgroup 版本。
* `GET /info` 现在返回一个 `DefaultAddressPools` 字段，包含本地网络的自定义默认地址池列表，可以在 `daemon.json` 文件或 `--default-address-pool` dockerd 选项中指定。
* `POST /services/create` 和 `POST /services/{id}/update` 现在支持 `BindOptions.NonRecursive`。
* 如果 `GET /info` 中的 `ClusterStore` 和 `ClusterAdvertise` 字段包含空值，则已弃用并现在被省略。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。
* `filter`（单数）查询参数在 Docker 1.13 中已弃用，取而代之的是 `filters` 选项，现已从 `GET /images/json` 端点中删除。使用 API 版本 1.40 或更低版本时，该参数仍然可用。
* `GET /services` 现在作为 `ContainerSpec` 的一部分返回 `CapAdd` 和 `CapDrop`。
* `GET /services/{id}` 现在作为 `ContainerSpec` 的一部分返回 `CapAdd` 和 `CapDrop`。
* `POST /services/create` 现在接受 `CapAdd` 和 `CapDrop` 作为 `ContainerSpec` 的一部分。
* `POST /services/{id}/update` 现在接受 `CapAdd` 和 `CapDrop` 作为 `ContainerSpec` 的一部分。
* `GET /tasks` 现在作为 `ContainerSpec` 的一部分返回 `CapAdd` 和 `CapDrop`。
* `GET /tasks/{id}` 现在作为 `ContainerSpec` 的一部分返回 `CapAdd` 和 `CapDrop`。
* `GET /services` 现在在 `TaskTemplate.Resources.Limits` 中返回 `Pids`。
* `GET /services/{id}` 现在在 `TaskTemplate.Resources.Limits` 中返回 `Pids`。
* `POST /services/create` 现在在 `TaskTemplate.Resources.Limits` 中接受 `Pids`。
* `POST /services/{id}/update` 现在在 `TaskTemplate.Resources.Limits` 中接受 `Pids` 以限制最大 PID 数。
* `GET /tasks` 现在在 `TaskTemplate.Resources.Limits` 中返回 `Pids`。
* `GET /tasks/{id}` 现在在 `TaskTemplate.Resources.Limits` 中返回 `Pids`。
* `POST /containers/create` 现在接受格式为 `os[/arch[/variant]]` 的 `platform` 查询参数。

  设置后，守护进程检查请求的镜像是否存在于本地镜像缓存中，具有给定的 OS 和架构，否则返回 `404` 状态。

  如果_未_设置该选项，则使用主机的本机 OS 和架构在镜像缓存中查找镜像。但是，如果未传递平台且给定的镜像_确实_存在于本地镜像缓存中，但其 OS 或架构不匹配，则会使用可用镜像创建容器，并在响应的 `Warnings` 字段中添加警告，例如；

      WARNING: 请求的镜像平台 (linux/arm64/v8) 不匹配
               检测到的主机平台 (linux/amd64)，并且未请求特定平台

* Linux 上的 `POST /containers/create` 现在接受 `HostConfig.CgroupnsMode` 属性。将属性设置为 `host` 以在守护进程的 cgroup 命名空间中创建容器，或设置为 `private` 以在其自己的私有 cgroup 命名空间中创建容器。每个守护进程的默认值为 `host`，可以使用 `CgroupNamespaceMode` 守护进程配置参数更改。
* `GET /info` 现在返回一个 `OSVersion` 字段，包含操作系统的版本。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。
* 如果 `GET /info` 没有要设置的值，则不再返回 `SystemStatus` 字段。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。
* `GET /services` 现在接受查询参数 `status`。设置为 `true` 时，返回的服务将包括 `ServiceStatus`，它提供服务的 Desired、Running 和 Completed 任务计数。
* `GET /services` 现在可以在 `ServiceSpec` 中的 `Mode` 中包括 `ReplicatedJob` 或 `GlobalJob`。
* `GET /services/{id}` 现在可以在 `ServiceSpec` 中的 `Mode` 中包括 `ReplicatedJob` 或 `GlobalJob`。
* `POST /services/create` 现在接受 `ReplicatedJob 或 `GlobalJob` 作为 `ServiceSpec.Mode`。
* `POST /services/{id}/update` 接受更新 `ServiceSpec.Mode` 中 `ReplicatedJob` 对象的字段。但是，服务模式仍然无法更改。
* `GET /services` 现在在模式为 `ReplicatedJob` 或 `GlobalJob` 的服务上包括 `JobStatus`。
* `GET /services/{id}` 现在在模式为 `ReplicatedJob` 或 `GlobalJob` 的服务上包括 `JobStatus`。
* `GET /tasks` 现在在从作业模式服务生成的任务上包括 `JobIteration`。
* `GET /tasks/{id}` 现在在从作业模式服务生成的任务上包括 `JobIteration`。
* `GET /containers/{id}/stats` 现在接受查询参数（`one-shot`），当与 `stream=false` 一起使用时，获取单组统计信息，而不是等待两个收集周期在 1 秒内获得 2 个 CPU 统计信息。
* `HostConfig.Resources` 中的 `KernelMemory` 字段现已弃用。
* `Info` 中的 `KernelMemory` 字段现已弃用。
* `GET /services` 现在作为 `ContainerSpec` 的一部分返回 `Ulimits`。
* `GET /services/{id}` 现在作为 `ContainerSpec` 的一部分返回 `Ulimits`。
* `POST /services/create` 现在接受 `Ulimits` 作为 `ContainerSpec` 的一部分。
* `POST /services/{id}/update` 现在接受 `Ulimits` 作为 `ContainerSpec` 的一部分。

## v1.40 API 更改

* `/_ping` 端点现在可以使用 `GET` 或 `HEAD` 请求访问。使用 `HEAD` 请求访问时，返回所有标头，但正文为空（`Content-Length: 0`）。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。建议客户端尝试使用 `HEAD`，但如果 `HEAD` 请求失败，则回退到 `GET`。
* `GET /_ping` 和 `HEAD /_ping` 现在设置 `Cache-Control` 和 `Pragma` 标头以防止结果被缓存。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。
* `GET /services` 现在作为 `ContainerSpec` 的一部分返回 `Sysctls`。
* `GET /services/{id}` 现在作为 `ContainerSpec` 的一部分返回 `Sysctls`。
* `POST /services/create` 现在接受 `Sysctls` 作为 `ContainerSpec` 的一部分。
* `POST /services/{id}/update` 现在接受 `Sysctls` 作为 `ContainerSpec` 的一部分。
* `POST /services/create` 现在接受 `Config` 作为 `ContainerSpec.Privileges.CredentialSpec` 的一部分。
* `POST /services/{id}/update` 现在接受 `Config` 作为 `ContainerSpec.Privileges.CredentialSpec` 的一部分。
* `POST /services/create` 现在在 `ContainerSpec.Configs` 中包含 `Runtime` 作为选项
* `POST /services/{id}/update` 现在在 `ContainerSpec.Configs` 中包含 `Runtime` 作为选项
* `GET /tasks` 现在作为 `ContainerSpec` 的一部分返回 `Sysctls`。
* `GET /tasks/{id}` 现在作为 `ContainerSpec` 的一部分返回 `Sysctls`。
* `GET /networks` 现在支持 `dangling` 过滤器类型。设置为 `true`（或 `1`）时，端点返回所有未被容器使用的网络。设置为 `false`（或 `0`）时，仅返回被一个或多个容器使用的网络。
* `GET /nodes` 现在支持过滤器类型 `node.label` 以基于 node.label 过滤节点。标签过滤器的格式为 `node.label=<key>`/`node.label=<key>=<value>` 以返回具有指定标签的节点，或 `node.label!=<key>`/`node.label!=<key>=<value>` 以返回没有指定标签的节点。
* `POST /containers/create` 现在在使用 Fluentd 日志驱动程序时在 `HostConfig.LogConfig.Config` 中接受 `fluentd-async` 选项。此选项弃用 `fluentd-async-connect` 选项，该选项保持功能，但将在未来版本中删除。建议用户今后使用 `fluentd-async` 选项。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。
* `POST /containers/create` 现在在使用 Fluentd 日志驱动程序时在 `HostConfig.LogConfig.Config` 中接受 `fluentd-request-ack` 选项。如果启用，Fluentd 日志驱动程序会发送带有唯一 ID 的 chunk 选项。服务器将以确认响应。此选项提高了消息传输的可靠性。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。
* `POST /containers/create`、`GET /containers/{id}/json` 和 `GET /containers/json` 现在支持 `BindOptions.NonRecursive`。
* `POST /swarm/init` 现在接受 `DataPathPort` 属性以设置数据路径端口号。
* `GET /info` 现在返回有关 swarm 中当前使用的 `DataPathPort` 的信息
* `GET /info` 现在返回 `PidsLimit` 布尔值以指示主机内核是否启用了 PID 限制支持。
* 当守护进程在 rootless 模式下运行时，`GET /info` 现在在 `SecurityOptions` 中包含 `name=rootless`。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。
* 当守护进程在 rootless 模式下运行时，`GET /info` 现在返回 `none` 作为 `CgroupDriver`。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。
* `POST /containers/create` 现在接受 `DeviceRequests` 作为 `HostConfig` 的一部分。可用于设置 Nvidia GPU。
* `GET /swarm` 端点现在返回 DataPathPort 信息
* `POST /containers/create` 现在采用 `KernelMemoryTCP` 字段为内核 TCP 缓冲区内存设置硬限制。
* `GET /service` 现在作为 `Placement` 的一部分返回 `MaxReplicas`。
* `GET /service/{id}` 现在作为 `Placement` 的一部分返回 `MaxReplicas`。
* `POST /service/create` 和 `POST /services/(id or name)/update` 现在将字段 `MaxReplicas` 作为服务 `Placement` 的一部分，允许指定每个节点的最大副本数。
* Linux 上的 `POST /containers/create` 现在默认创建具有 `HostConfig.IpcMode=private` 的容器（如果未明确指定 IpcMode）。可以使用 `DefaultIpcMode` 守护进程配置参数将每个守护进程的默认值更改回 `shareable`。
* `POST /containers/{id}/update` 现在接受 `PidsLimit` 字段以调整容器的 PID 限制。设置 `0` 或 `-1` 表示无限制。保留 `null` 不更改当前值。
* `POST /build` 现在在使用 BuildKit 模式时接受 `outputs` 键以配置构建输出。

## V1.39 API 更改

* 如果守护进程无法获取此信息，`GET /info` 现在返回空字符串而不是 `<unknown>` 用于 `KernelVersion` 和 `OperatingSystem`。
* `GET /info` 现在返回有关产品许可证的信息（如果已将许可证应用于守护进程）。
* `GET /info` 现在返回一个 `Warnings` 字段，包含有关缺失功能或与守护进程配置相关的问题的警告和信息消息。
* `POST /swarm/init` 现在接受 `DefaultAddrPool` 属性以设置全局范围的默认地址池
* `POST /swarm/init` 现在接受 `SubnetSize` 属性，通过为每个此类网络提供子网掩码的长度来设置全局范围网络
* `POST /session`（在 [V1.31](#v131-api-changes) 中添加）不再是实验性的。此端点可用于在客户端和守护进程之间运行交互式长时间运行的协议。

## V1.38 API 更改

* `GET /tasks` 和 `GET /tasks/{id}` 现在返回一个 `NetworkAttachmentSpec` 字段，包含连接到"可附加"swarm 范围网络的非服务容器的 `ContainerID`。

## v1.37 API 更改

* `POST /containers/create` 和 `POST /services/create` 现在支持暴露 SCTP 端口。
* `POST /configs/create` 和 `POST /configs/{id}/create` 现在接受 `Templating` 驱动程序。
* `GET /configs` 和 `GET /configs/{id}` 现在返回配置的 `Templating` 驱动程序。
* `POST /secrets/create` 和 `POST /secrets/{id}/create` 现在接受 `Templating` 驱动程序。
* `GET /secrets` 和 `GET /secrets/{id}` 现在返回密钥的 `Templating` 驱动程序。

## v1.36 API 更改

* 当 exec 进程终止时，`Get /events` 现在返回 `exec_die` 事件。


## v1.35 API 更改

* `POST /services/create` 和 `POST /services/(id)/update` 现在在容器规范上接受 `Isolation` 字段以设置运行服务的容器的隔离技术（`default`、`process` 或 `hyperv`）。此配置仅用于 Windows 容器。
* `GET /containers/(name)/logs` 现在支持额外的查询参数：`until`，它返回在指定时间戳之前发生的日志行。
* `POST /containers/{id}/exec` 现在接受 `WorkingDir` 属性以设置 exec 进程的工作目录，独立于容器的工作目录。
* `Get /version` 现在返回一个 `Platform.Name` 字段，可由使用 Moby 作为基础的产品用于返回有关平台的信息。
* `Get /version` 现在返回一个 `Components` 字段，可用于返回有关使用的组件的信息。有关引擎本身的信息现在作为"Component"版本包含，并包含顶级 `Version`、`GitCommit`、`APIVersion`、`MinAPIVersion`、`GoVersion`、`Os`、`Arch`、`BuildTime`、`KernelVersion` 和 `Experimental` 字段的所有信息。今后，来自 `Components` 部分的信息优先于它们的顶级对应项。


## v1.34 API 更改

* `POST /containers/(name)/wait?condition=removed` 现在也在容器删除失败的情况下返回。向响应 JSON 添加了指向名为 `Error` 的结构的指针，以指示失败。如果 `Error` 为 `null`，则容器删除成功，否则可从 `Error.Message` 字段获得指示容器删除失败原因的错误消息文本。

## v1.33 API 更改

* `GET /events` 现在支持过滤 4 种更多类型的事件：`config`、`node`、`secret` 和 `service`。

## v1.32 API 更改

* `POST /images/create` 现在接受格式为 `os[/arch[/variant]]` 的 `platform` 参数。
* `POST /containers/create` 现在接受 `HostConfig.IpcMode` 属性的附加值。新值为 `private`、`shareable` 和 `none`。
* `DELETE /networks/{id or name}` 修复了 `name` 等于另一个网络名称的问题能够掩盖该 `id` 的问题。如果存在具有给定_名称_的网络，以及具有给定 _id_ 的网络，则现在删除具有给定 _id_ 的网络。此更改未版本化，如果守护进程具有此修补程序，则会影响所有 API 版本。

## v1.31 API 更改

* 当密钥不存在时，`DELETE /secrets/(name)` 现在返回状态码 404 而不是 500。
* 当创建已存在的密钥时，`POST /secrets/create` 现在返回状态码 409 而不是 500。
* `POST /secrets/create` 现在接受 `Driver` 结构，允许将 `Name` 和特定于驱动程序的 `Options` 传递给在外部密钥存储中存储密钥。如果使用默认（内部）密钥存储，则可以省略 `Driver` 属性。
* `GET /secrets/(id)` 和 `GET /secrets` 现在返回一个 `Driver` 结构，包含用于存储密钥的外部密钥存储的 `Name` 和特定于驱动程序的 `Options`。如果未使用外部存储，则省略 `Driver` 属性。
* 当更新不是标签的密钥内容时，`POST /secrets/(name)/update` 现在返回状态码 400 而不是 500。
* 当降级最后一个节点失败时，`POST /nodes/(name)/update` 现在返回状态码 400 而不是 500。
* `GET /networks/(id or name)` 现在采用可选的查询参数 `scope`，它将根据范围（`local`、`swarm` 或 `global`）过滤网络。
* `POST /session` 是一个新端点，可用于在客户端和守护进程之间运行交互式长时间运行的协议。此端点是实验性的，仅当守护进程启用了实验性功能时才可用。
* `GET /images/(name)/get` 现在包含一个 `ImageMetadata` 字段，其中包含引擎本地的镜像元数据，不属于镜像配置的一部分。
* 当 `TaskTemplate.Runtime` 设置为 `plugin` 时，`POST /services/create` 现在接受 `PluginSpec`
* `GET /events` 现在支持配置事件 `create`、`update` 和 `remove`，当用户创建、更新或删除配置时发出
* `GET /volumes/` 和 `GET /volumes/{name}` 现在返回一个 `CreatedAt` 字段，包含卷的创建日期/时间。如果卷的创建日期/时间未知，则省略此字段。对于范围为"global"的卷，此字段表示卷的本地_实例_的创建日期/时间，可能与不同节点上相同卷的实例不同。
* `GET /system/df` 现在返回 `Volumes` 的 `CreatedAt` 字段。有关此字段的说明，请参阅 `/volumes/` 端点。

## v1.30 API 更改

* `GET /info` 现在返回支持的日志驱动程序列表，包括插件。
* `GET /info` 和 `GET /swarm` 现在返回集群范围的 swarm CA 信息（如果节点在 swarm 中）：集群根 CA 证书，以及集群 TLS 叶证书颁发者的主题和公钥。它还显示所需的 CA 签名证书（如果作为规范的一部分提供了任何证书）。
* `POST /build/` 现在（当不静默时）在 JSON 输出流中生成一个 `Aux` 消息，每个生成的镜像的有效载荷为 `types.BuildResult`。最后一条此类消息将引用构建产生的镜像。
* `GET /nodes` 和 `GET /nodes/{id}` 现在返回有关 swarm TLS 信息的附加信息（如果节点是 swarm 的一部分）：受信任的根 CA，以及颁发者的主题和公钥。
* `GET /distribution/(name)/json` 是一个新端点，为镜像名称返回带有有效载荷 `types.DistributionInspect` 的 JSON 输出流。它包括一个带有摘要的描述符，以及直接联系仓库检索的支持平台。
* `POST /swarm/update` 现在接受 3 个额外参数作为 swarm 规范 CA 配置的一部分；swarm 所需的 CA 证书、swarm 所需的 CA 密钥（如果不使用外部证书），以及强制 swarm 生成并旋转到新 CA 证书/密钥对的可选参数。
* `POST /service/create` 和 `POST /services/(id or name)/update` 现在将字段 `Platforms` 作为服务 `Placement` 的一部分，允许指定服务支持的平台。
* `POST /containers/(name)/wait` 现在接受 `condition` 查询参数以指示要等待的状态更改条件。此外，响应标头现在会立即返回，以确认服务器已为客户端注册了等待回调。
* `POST /swarm/init` 现在接受 `DataPathAddr` 属性以设置用于数据流量的 IP 地址或网络接口
* `POST /swarm/join` 现在接受 `DataPathAddr` 属性以设置用于数据流量的 IP 地址或网络接口
* `GET /events` 现在支持服务、节点和密钥事件，当用户创建、更新和删除服务、节点和密钥时发出
* `GET /events` 现在支持网络删除事件，当用户删除 swarm 范围的网络时发出
* `GET /events` 现在支持过滤器类型 `scope`，其中支持的值可以是 swarm 和 local
* `PUT /containers/(name)/archive` 现在接受 `copyUIDGID` 参数以允许将 UID/GID 映射复制到目标文件或目录。

## v1.29 API 更改

* `DELETE /networks/(name)` 现在允许删除 ingress 网络，即用于提供路由网格的网络。
* `POST /networks/create` 现在通过指定 `Ingress` 布尔字段支持创建 ingress 网络。截至目前，仅在使用 overlay 网络驱动程序时支持此功能。
* `GET /networks/(name)` 现在返回一个 `Ingress` 字段，显示网络是否为 ingress 网络。
* `GET /networks/` 现在支持 `scope` 过滤器以根据网络模式（`swarm`、`global` 或 `local`）过滤网络。
* `POST /containers/create`、`POST /service/create` 和 `POST /services/(id or name)/update` 现在将字段 `StartPeriod` 作为 `HealthConfig` 的一部分，允许指定容器不应被视为不健康的时期，即使健康检查未通过。
* `GET /services/(id)` 现在接受 `insertDefaults` 查询参数以将默认值合并到服务检查输出中。
* `POST /containers/prune`、`POST /images/prune`、`POST /volumes/prune` 和 `POST /networks/prune` 现在支持 `label` 过滤器以根据标签过滤容器、镜像、卷或网络。标签过滤器的格式可以是 `label=<key>`/`label=<key>=<value>` 以删除具有指定标签的项目，或 `label!=<key>`/`label!=<key>=<value>` 以删除没有指定标签的项目。
* `POST /services/create` 现在接受 `Privileges` 作为 `ContainerSpec` 的一部分。权限目前包括 `CredentialSpec` 和 `SELinuxContext`。

## v1.28 API 更改

* `POST /containers/create` 现在包含一个 `Consistency` 字段，以指定每个 `Mount` 的一致性级别，可能值为 `default`、`consistent`、`cached` 或 `delegated`。
* `GET /containers/create` 现在在 `HostConfig` 中采用 `DeviceCgroupRules` 字段，允许为创建的容器设置自定义设备 cgroup 规则。
* `GET /networks/(id or name)` 的可选查询参数 `verbose` 现在将列出给定网络上具有所有任务的所有服务，包括非本地任务。
* `GET /containers/(id or name)/attach/ws` 现在为 API 版本 >= v1.28 返回 WebSocket 二进制帧格式，为 API 版本 < v1.28 返回 WebSocket 文本帧格式，以实现向后兼容性。
* `GET /networks` 经过优化，仅返回所有网络和网络特定信息的列表。从此 API 中删除了附加到特定网络的所有容器列表，仅使用网络特定的 `GET /networks/{network-id}` 可用。
* `GET /containers/json` 现在支持 `publish` 和 `expose` 过滤器以过滤暴露或发布某些端口的容器。
* `POST /services/create` 和 `POST /services/(id or name)/update` 现在接受 `ReadOnly` 参数，它将容器的根文件系统挂载为只读。
* `POST /build` 现在接受 `extrahosts` 参数以指定在构建期间使用的主机到 ip 映射。
* `POST /services/create` 和 `POST /services/(id or name)/update` 现在接受 `rollback` 值用于 `FailureAction`。
* `POST /services/create` 和 `POST /services/(id or name)/update` 现在接受一个可选的 `RollbackConfig` 对象，它指定回滚选项。
* `GET /services` 现在支持 `mode` 过滤器以根据服务模式（`global` 或 `replicated`）过滤服务。
* `POST /containers/(name)/update` 现在支持更新 `NanoCpus`，它表示以 10<sup>-9</sup> CPU 单位的 CPU 配额。
* `POST /plugins/{name}/disable` 现在接受 `force` 查询参数以禁用插件，即使仍在使用中。

## v1.27 API 更改

* `GET /containers/(id or name)/stats` 现在在 `precpu_stats` 和 `cpu_stats` 中都包含一个 `online_cpus` 字段。如果此字段为 `nil`，则为了与旧守护进程兼容，应使用相应的 `cpu_usage.percpu_usage` 数组的长度。

## v1.26 API 更改

* `POST /plugins/(plugin name)/upgrade` 升级插件。

## v1.25 API 更改

* API 版本现在在所有 API 调用中都是必需的。例如，不再只是请求 `/containers/json`，现在必须请求 `/v1.25/containers/json`。
* `GET /version` 现在返回 `MinAPIVersion`。
* `POST /build` 接受 `networkmode` 参数以指定构建期间使用的网络。
* `GET /images/(name)/json` 现在在填充时返回 `OsVersion`
* `GET /images/(name)/json` 不再包含 `RootFS.BaseLayer` 字段。此字段用于使用预安装在主机上的基础镜像（`RootFS.Type` `layers+base`）的 Windows 镜像，不再支持，`RootFS.BaseLayer` 字段已被删除。
* `GET /info` 现在返回 `Isolation`。
* `POST /containers/create` 现在在 HostConfig 中采用 `AutoRemove`，以在容器进程退出时在守护进程端启用自动删除容器。
* `GET /containers/json` 和 `GET /containers/(id or name)/json` 现在在容器被删除时返回 `"removing"` 作为 `State.Status` 字段的值。以前，状态返回为"exited"。
* `GET /containers/json` 现在接受 `removing` 作为 `status` 过滤器的有效值。
* `GET /containers/json` 现在支持按 `health` 状态过滤容器。
* `DELETE /volumes/(name)` 现在接受 `force` 查询参数以强制删除已被卷驱动程序插件带外删除的卷。
* `POST /containers/create/` 和 `POST /containers/(name)/update` 现在验证重启策略。
* `POST /containers/create` 现在验证 NetworkingConfig 中的 IPAMConfig，并返回无效的 IPv4 和 IPv6 地址错误（`docker create/run` 中的 `--ip` 和 `--ip6`）。
* `POST /containers/create` 现在在 `HostConfig` 中采用 `Mounts` 字段，它替换 `Binds`、`Volumes` 和 `Tmpfs`。*注意*：`Binds`、`Volumes` 和 `Tmpfs` 仍然可用，可以与 `Mounts` 结合使用。
* `POST /build` 现在在开始构建之前对 `Dockerfile` 执行初步验证，如果语法不正确则返回错误。请注意，此更改是_未版本化的_，并应用于所有 API 版本。
* `POST /build` 接受 `cachefrom` 参数以指定用于构建缓存的镜像。
* `GET /networks/` 端点现在正确返回_所有_网络的列表，而不是在提供尾部斜杠但没有 `name` 或 `id` 的情况下返回默认网络。
* `DELETE /containers/(name)` 端点现在在容器名称处于删除进行中状态时返回错误 `removal of container name is already in progress`，状态码为 400。
* `GET /containers/json` 现在支持 `is-task` 过滤器以过滤作为任务的容器（swarm 模式下服务的一部分）。
* `POST /containers/create` 现在采用 `StopTimeout` 字段。
* `POST /services/create` 和 `POST /services/(id or name)/update` 现在接受 `Monitor` 和 `MaxFailureRatio` 参数，它们控制对服务更新期间失败的响应。
* `POST /services/(id or name)/update` 现在接受 `TaskTemplate` 内的 `ForceUpdate` 参数，即使没有通常会触发更新的更改，也会导致服务更新。
* `POST /services/create` 和 `POST /services/(id or name)/update` 现在返回一个 `Warnings` 数组。
* `GET /networks/(name)` 现在在响应中返回字段 `Created` 以显示网络创建时间。
* `POST /containers/(id or name)/exec` 现在接受一个 `Env` 字段，它保存要在命令执行上下文中设置的环境变量列表。
* `GET /volumes`、`GET /volumes/(name)` 和 `POST /volumes/create` 现在返回 `Options` 字段，它保存创建卷时使用的驱动程序特定选项。
* `GET /exec/(id)/json` 现在返回 `Pid`，它是执行进程的系统 pid。
* `POST /containers/prune` 修剪停止的容器。
* `POST /images/prune` 修剪未使用的镜像。
* `POST /volumes/prune` 修剪未使用的卷。
* `POST /networks/prune` 修剪未使用的网络。
* 每个 API 响应现在都包含一个 `Docker-Experimental` 标头，指定是否启用了实验性功能（值可以是 `true` 或 `false`）。
* 每个 API 响应现在都包含一个 `API-Version` 标头，指定服务器的默认 API 版本。
* `hostConfig` 选项现在接受字段 `CpuRealtimePeriod` 和 `CpuRtRuntime`，以在内核中启用 `CONFIG_RT_GROUP_SCHED` 时将 cpu 运行时分配给 rt 任务。
* `GET /info` 响应中的 `SecurityOptions` 字段现在在守护进程中启用用户命名空间时包含 `userns`。
* `GET /nodes` 和 `GET /node/(id or name)` 现在作为节点 `Status` 的一部分返回 `Addr`，这是该节点连接到管理器的地址。
* `HostConfig` 字段现在包含 `NanoCpus`，它表示以 10<sup>-9</sup> CPU 单位的 CPU 配额。
* `GET /info` 现在返回有关安全选项的更结构化的信息。
* `HostConfig` 字段现在包含 `CpuCount`，它表示容器可用于执行的 CPU 数量。仅限 Windows 守护进程。
* `POST /services/create` 和 `POST /services/(id or name)/update` 现在接受 `TTY` 参数，它在容器中分配伪 TTY。
* `POST /services/create` 和 `POST /services/(id or name)/update` 现在接受 `DNSConfig` 参数，它通过 `Nameservers`、`Search` 和 `Options` 在解析器配置文件（resolv.conf）中指定与 DNS 相关的配置。
* `POST /services/create` 和 `POST /services/(id or name)/update` 现在在服务 `TaskSpec.Placement.Constraints` 字段中支持 `node.platform.arch` 和 `node.platform.os` 约束。
* `GET /networks/(id or name)` 现在包括 swarm 模式 overlay 网络的所有对等节点的 IP 和名称。
* `GET /plugins` 列出插件。
* `POST /plugins/pull?name=<plugin name>` 拉取插件。
* `GET /plugins/(plugin name)` 检查插件。
* `POST /plugins/(plugin name)/set` 配置插件。
* `POST /plugins/(plugin name)/enable` 启用插件。
* `POST /plugins/(plugin name)/disable` 禁用插件。
* `POST /plugins/(plugin name)/push` 推送插件。
* `POST /plugins/create?name=(plugin name)` 创建插件。
* `DELETE /plugins/(plugin name)` 删除插件。
* `POST /node/(id or name)/update` 现在接受 `id` 或 `name` 来标识要更新的节点。
* `GET /images/json` 现在支持 `reference` 过滤器。
* `GET /secrets` 返回有关密钥的信息。
* `POST /secrets/create` 创建密钥。
* `DELETE /secrets/{id}` 删除密钥 `id`。
* `GET /secrets/{id}` 返回有关密钥 `id` 的信息。
* `POST /secrets/{id}/update` 更新密钥 `id`。
* `POST /services/(id or name)/update` 现在接受服务名称或服务 id 前缀作为参数。
* `POST /containers/create` 添加了 2 个在所有日志驱动程序上工作的内置日志选项，`mode`（`blocking`|`non-blocking`）和 `max-buffer-size`（例如 `2m`），它启用非阻塞日志缓冲区。
* `POST /containers/create` 现在采用 `HostConfig.Init` 字段以在容器内运行 init，该 init 转发信号并回收进程。

## v1.24 API 更改

* `POST /containers/create` 现在采用 `StorageOpt` 字段。
* `GET /info` 现在返回 `SecurityOptions` 字段，显示是否支持 `apparmor`、`seccomp` 或 `selinux`。
* `GET /info` 不再返回 `ExecutionDriver` 属性。在 Docker 1.11 中与 ContainerD 集成后，此属性不再使用。
* `GET /networks` 现在支持按 `label` 和 `driver` 过滤。
* `GET /containers/json` 现在支持按 `network` 名称或 id 过滤容器。
* `POST /containers/create` 现在采用 `IOMaximumBandwidth` 和 `IOMaximumIOps` 字段。仅限 Windows 守护进程。
* `POST /containers/create` 现在在未指定命令时返回 HTTP 400"bad parameter"消息（而不是 HTTP 500"server error"）
* `GET /images/search` 现在采用 `filters` 查询参数。
* `GET /events` 现在支持 `reload` 事件，当守护进程配置重新加载时发出。
* `GET /events` 现在支持按守护进程名称或 ID 过滤。
* `GET /events` 现在支持 `detach` 事件，在从容器进程分离时发出。
* `GET /events` 现在支持 `exec_detach` 事件，在从 exec 进程分离时发出。
* `GET /images/json` 现在支持过滤器 `since` 和 `before`。
* `POST /containers/(id or name)/start` 不再接受 `HostConfig`。
* `POST /images/(name)/tag` 不再有 `force` 查询参数。
* `GET /images/search` 现在支持最大返回搜索结果 `limit`。
* `POST /containers/{name:.*}/copy` 现在已删除，从此 API 版本开始出错。
* API 错误现在作为 JSON 而不是纯文本返回。
* `POST /containers/create` 和 `POST /containers/(id)/start` 允许您配置内核参数（sysctls）以在容器中使用。
* `POST /containers/<container ID>/exec` 和 `POST /exec/<exec ID>/start` 不再期望存在"Container"字段。此属性未使用，不再由 docker 客户端发送。
* `POST /containers/create/` 现在验证主机名（应该是有效的 RFC 1123 主机名）。
* `POST /containers/create/` `HostConfig.PidMode` 字段现在接受 `container:<name|id>`，以使容器加入现有容器的 PID 命名空间。

## v1.23 API 更改

* `GET /containers/json` 返回容器的状态，`created`、`restarting`、`running`、`paused`、`exited` 或 `dead` 之一。
* `GET /containers/json` 返回容器的挂载点。
* `GET /networks/(name)` 现在返回一个 `Internal` 字段，显示网络是否为内部网络。
* `GET /networks/(name)` 现在返回一个 `EnableIPv6` 字段，显示网络是否启用了 ipv6。
* `POST /containers/(name)/update` 现在支持更新容器的重启策略。
* `POST /networks/create` 现在通过设置 `EnableIPv6` 字段支持在网络上启用 ipv6（使用标签执行此操作将不再有效）。
* `GET /info` 现在返回 `CgroupDriver` 字段，显示守护进程使用的 cgroup 驱动程序；`cgroupfs` 或 `systemd`。
* `GET /info` 现在返回 `KernelMemory` 字段，显示是否支持"kernel memory limit"。
* `POST /containers/create` 现在采用 `PidsLimit` 字段，如果内核 >= 4.3 并且支持 pids cgroup。
* `GET /containers/(id or name)/stats` 现在返回 `pids_stats`，如果内核 >= 4.3 并且支持 pids cgroup。
* `POST /containers/create` 现在允许您覆盖用户命名空间重新映射并为容器使用特权选项。
* `POST /containers/create` 现在允许为命名卷指定 `nocopy`，这会禁用从容器路径到卷的自动复制。
* `POST /auth` 现在在仓库支持时返回 `IdentityToken`。
* `POST /containers/create` 在指定 `Hostname` 和 `Domainname` 字段时，将导致容器的主机名设置为 `Hostname`，而不是 `Hostname.Domainname`。
* `GET /volumes` 现在支持更多过滤器，新添加的过滤器是 `name` 和 `driver`。
* `GET /containers/(id or name)/logs` 现在接受 `details` 查询参数以流式传输提供给容器 `LogOpts` 的额外属性，例如环境变量和标签，以及日志。
* `POST /images/load` 现在返回进度信息作为 JSON 流，并有一个 `quiet` 查询参数来抑制进度详细信息。

## v1.22 API 更改

* 从 `POST /containers/create` 和 `GET /containers/(id)/json` 中删除了 `HostConfig.LxcConf` 字段，不再可用。
* `POST /container/(name)/update` 更新容器的资源。
* `GET /containers/json` 在 Windows 上支持过滤器 `isolation`。
* `GET /containers/json` 现在返回容器的网络列表。
* `GET /info` 现在返回 `Architecture` 和 `OSType` 字段，提供有关守护进程运行的主机架构和操作系统类型的信息。
* `GET /networks/(name)` 现在为附加到网络的每个容器返回一个 `Name` 字段。
* `GET /version` 现在以 RFC3339Nano 格式返回 `BuildTime` 字段，使其与 API 返回的其他日期/时间值一致。
* `AuthConfig` 现在支持用于基于令牌的身份验证的 `registrytoken`
* `POST /containers/create` 现在对 `HostConfig.KernelMemory` 有 4M 最小值限制
* 如果在推送或拉取完成之前关闭进行 API 请求的 HTTP 连接，则使用 `POST /images/(name)/push` 启动的推送和使用 `POST /images/create` 启动的拉取将被取消。
* `POST /containers/create` 现在允许您为设备设置读/写速率限制（以字节/秒或 IO/秒为单位）。
* `GET /networks` 现在支持按 `name`、`id` 和 `type` 过滤。
* `POST /containers/create` 现在允许您为容器设置静态 IPv4 和/或 IPv6 地址。
* `POST /networks/(id)/connect` 现在允许您为容器设置静态 IPv4 和/或 IPv6 地址。
* `GET /info` 现在包括运行、停止和暂停的容器数量。
* `POST /networks/create` 现在通过设置 `Internal` 字段支持限制对网络的外部访问。
* `POST /networks/(id)/disconnect` 现在包含一个 `Force` 选项以强制断开容器与网络的连接
* `GET /containers/(id)/json` 现在返回容器的 `NetworkID`。
* `POST /networks/create` 现在支持 IPAM 配置中的选项字段，为自定义 IPAM 插件提供选项。
* `GET /networks/{network-id}` 现在在可用时返回自定义 IPAM 插件的 IPAM 配置选项。
* `GET /networks/<network-id>` 现在返回用户定义网络的子网信息。
* `GET /info` 现在可以返回 `SystemStatus` 字段，用于返回有关构建在引擎之上的应用程序的附加信息。

## v1.21 API 更改

* `GET /volumes` 列出来自所有卷驱动程序的卷。
* `POST /volumes/create` 创建卷。
* `GET /volumes/(name)` 获取有关卷的低级信息。
* `DELETE /volumes/(name)` 删除具有指定名称的卷。
* `VolumeDriver` 从 `config` 移至 `HostConfig` 以使配置可移植。
* `GET /images/(name)/json` 现在返回有关镜像的 `RepoTags` 和 `RepoDigests` 的信息。
* `config` 选项现在接受字段 `StopSignal`，它指定用于杀死容器的信号。
* `GET /containers/(id)/stats` 将分别为每个接口返回网络信息。
* `HostConfig` 选项现在包含 `DnsOptions` 字段以配置容器的 DNS 选项。
* `POST /build` 现在可选地采用构建时变量的序列化映射。
* `GET /events` 现在包含一个 `timenano` 字段，除了现有的 `time` 字段。
* `GET /events` 现在支持按镜像和容器标签过滤。
* `GET /info` 现在列出引擎版本信息并返回 `CPUShares` 和 `Cpuset` 的信息。
* `GET /containers/json` 将返回容器使用的镜像的 `ImageID`。
* `POST /exec/(name)/start` 现在在容器停止或暂停时返回 HTTP 409。
* `POST /containers/create` 现在在 HostConfig 中采用 `KernelMemory` 以指定内核内存限制。
* `GET /containers/(name)/json` 现在接受 `size` 参数。将此参数设置为"1"会在 `SizeRw` 和 `SizeRootFs` 字段中返回容器大小信息。
* `GET /containers/(name)/json` 现在返回一个 `NetworkSettings.Networks` 字段，详细说明每个网络的网络设置。此字段弃用 `NetworkSettings.EndpointID`、`NetworkSettings.Gateway`、`NetworkSettings.GlobalIPv6Address`、`NetworkSettings.GlobalIPv6PrefixLen`、`NetworkSettings.IPAddress`、`NetworkSettings.IPPrefixLen`、`NetworkSettings.IPv6Gateway`、`NetworkSettings.MacAddress` 字段，这些字段仍然为向后兼容性返回，但将在未来版本中删除。
* `GET /exec/(id)/json` 现在返回一个 `NetworkSettings.Networks` 字段，详细说明每个网络的网络设置。此字段弃用 `NetworkSettings.Gateway`、`NetworkSettings.IPAddress`、`NetworkSettings.IPPrefixLen` 和 `NetworkSettings.MacAddress` 字段，这些字段仍然为向后兼容性返回，但将在未来版本中删除。
* `HostConfig` 选项现在包含 `OomScoreAdj` 字段以调整坏启发式。此启发式选择在内存不足条件下 OOM 杀手杀死哪些进程。

## v1.20 API 更改

* `GET /containers/(id)/archive` 从容器获取文件系统内容的存档。
* `PUT /containers/(id)/archive` 上传要提取到容器文件系统内现有目录的内容存档。
* `POST /containers/(id)/copy` 已弃用，取而代之的是上述 `archive` 端点，可用于从容器下载文件和目录。
* `hostConfig` 选项现在接受字段 `GroupAdd`，它指定容器进程将运行的附加组列表。

## v1.19 API 更改

* 当守护进程检测到与客户端的版本不匹配时，通常是客户端比守护进程新时，现在返回 HTTP 400 而不是 404。
* `GET /containers/(id)/stats` 现在接受 `stream` bool 以获取仅一组统计信息并断开连接。
* `GET /containers/(id)/logs` 现在接受 `since` 时间戳参数。
* `GET /info` 字段 `Debug`、`IPv4Forwarding`、`MemoryLimit` 和 `SwapLimit` 现在作为布尔值而不是 int 返回。此外，端点现在返回新的布尔字段 `CpuCfsPeriod`、`CpuCfsQuota` 和 `OomKillDisable`。
* `hostConfig` 选项现在接受字段 `CpuPeriod` 和 `CpuQuota`
* `POST /build` 接受 `cpuperiod` 和 `cpuquota` 选项

## v1.18 API 更改

* `GET /version` 现在返回 `Os`、`Arch` 和 `KernelVersion`。
* `POST /containers/create` 和 `POST /containers/(id)/start` 允许您设置在容器中使用的 ulimit 设置。
* `GET /info` 现在返回 `SystemTime`、`HttpProxy`、`HttpsProxy` 和 `NoProxy`。
* `GET /images/json` 添加了一个 `RepoDigests` 字段以包括镜像摘要信息。
* `POST /build` 现在可以为构建创建的所有容器设置资源约束。
* `CgroupParent` 可以在主机配置中传递，以在特定 cgroup 下设置容器 cgroup。
* `POST /build` 关闭 HTTP 请求取消构建
* `POST /containers/(id)/exec` 在响应中包含 `Warnings` 字段。

### v1.17 API 更改

* 构建支持 `LABEL` 命令。使用此命令向镜像添加元数据。例如，您可以添加描述镜像内容的数据。`LABEL "com.example.vendor"="ACME Incorporated"`
* `POST /containers/(id)/attach` 和 `POST /exec/(id)/start`
* Docker 客户端现在使用 HTTP Upgrade 标头提示有关连接劫持的潜在代理。
* `POST /containers/create` 现在在容器创建时设置描述容器的标签。
* `GET /containers/json` 返回与容器关联的标签（`Labels`）。
* `GET /containers/(id)/json` 返回与容器关联的当前 exec 列表（`ExecIDs`）。此端点现在返回容器标签（`Config.Labels`）。
* `POST /containers/(id)/rename` 将容器 `id` 重命名为新名称。*
* `POST /containers/create` 和 `POST /containers/(id)/start` 调用者可以在主机配置中传递 `ReadonlyRootfs` 以将容器的根文件系统挂载为只读。
* `GET /containers/(id)/stats` 返回容器资源使用统计信息的实时流。
* `GET /images/json` 返回与每个镜像关联的标签（`Labels`）。


### v1.16 API 更改

* `GET /info` 返回机器上可用的 CPU 数量（`NCPU`），可用的总内存（`MemTotal`），描述正在运行的 Docker 守护进程的用户友好名称（`Name`），标识守护进程的唯一 ID（`ID`）以及守护进程标签列表（`Labels`）。
* `POST /containers/create` 调用者可以显式设置新容器的 MAC 地址。
* 卷现在在创建容器时初始化。
* `POST /containers/(id)/copy` 复制卷中包含的数据。

### v1.15 API 更改

* `POST /containers/create` 现在可以在创建容器时设置容器的 `HostConfig`。以前，这仅在启动容器时可用。

### v1.14 API 更改

* 使用 `force` 时，`DELETE /containers/(id)` 将立即使用 SIGKILL 杀死容器。
* `POST /containers/(id)/start` `HostConfig` 选项接受字段 `CapAdd`，它指定要添加的功能列表，以及字段 `CapDrop`，它指定要删除的功能列表。
* `POST /images/create` `fromImage` 和 `repo` 参数支持 `repo:tag` 格式。因此，`tag` 参数现在已过时。同时使用新格式和 `tag` 参数将返回错误。

## v1.13 API 更改

* `GET /containers/(name)/json`

**新功能！**
`HostConfig.Links` 字段现在正确填充

**新功能！**
`Sockets` 参数添加到 `/info` 端点，列出守护进程配置为监听的所有套接字。

`POST /containers/(name)/start`
`POST /containers/(name)/stop`

**新功能！**
如果容器的状态未修改，`start` 和 `stop` 现在将返回 304

`POST /commit`

**新功能！**
添加了一个 `pause` 参数（默认 `true`）以在提交期间暂停容器

## v1.12 API 更改

- `POST /build` 现在支持 `forcerm` 参数以始终删除容器。
- `GET /containers/(name)/json`，`GET /images/(name)/json`：JSON 键现在采用驼峰式大小写。
- `GET /images/search`：受信任的构建现在是自动构建，`is_trusted` 字段已重命名为 `is_automated`。
- `POST /images/(name)/insert` 端点已被删除。

## v1.11 API 更改

### 新功能

- 添加新的 `GET /_ping` 端点以检查 API 服务器是否准备好接受连接。
- `GET /events` 现在支持 `until` 参数以在给定时间戳后关闭连接。
- `GET /containers/(id)/logs` 现在是获取容器日志的首选方法。

## v1.10 API 更改

- `DELETE /images/(name)` 现在提供一个 `force` 参数以强制删除镜像，即使它在多个仓库中标记。
- `DELETE /images/(name)` 现在提供一个 `noprune` 参数以防止删除父镜像。
- `DELETE /containers/(id)` 现在提供一个 `force` 参数以强制删除容器，即使它当前正在运行。

## v1.9 API 更改

- `POST /build` 现在采用序列化的 ConfigFile，它用于解析用于拉取基础镜像的正确仓库身份验证凭据。之前实现接受 AuthConfig 对象的版本的客户端必须更新。

## v1.8 API 更改

- `POST /build` 现在将构建状态作为 JSON 流返回。在构建错误的情况下，它返回失败命令的退出状态。
- `GET /containers/(id)/json` 现在返回容器的主机配置。
- `POST /images/create`、`POST /images/(name)/insert` 和 `POST /images/(name)/push` 现在在 JSON 中包含一个 `progressDetail` 对象。现在可以在不解析字符串的情况下获取进度的当前值和总值。

## v1.7 API 更改

- `GET /images/viz` 端点已删除。`images --viz` 输出现在在客户端中生成，使用 `GET /images/json` 端点。
- `GET /images/json` 响应现在为每个镜像返回单个条目，带有一个嵌套属性，指示适用于该镜像的 repo/tags。

而不是：

    HTTP/1.1 200 OK
    Content-Type: application/json

    [
      {
        "VirtualSize": 131506275,
        "Size": 131506275,
        "Created": 1365714795,
        "Id": "8dbd9e392a964056420e5d58ca5cc376ef18e2de93b5cc90e868a1bbc8318c1c",
        "Tag": "12.04",
        "Repository": "ubuntu"
      },
      {
        "VirtualSize": 131506275,
        "Size": 131506275,
        "Created": 1365714795,
        "Id": "8dbd9e392a964056420e5d58ca5cc376ef18e2de93b5cc90e868a1bbc8318c1c",
        "Tag": "latest",
        "Repository": "ubuntu"
      }
    ]

返回的 json 看起来像这样：

    HTTP/1.1 200 OK
    Content-Type: application/json

    [
      {
         "RepoTags": [
           "ubuntu:12.04",
           "ubuntu:latest"
         ],
         "Id": "8dbd9e392a964056420e5d58ca5cc376ef18e2de93b5cc90e868a1bbc8318c1c",
         "Created": 1365714795,
         "Size": 131506275,
         "VirtualSize": 131506275
      }
    ]

## v1.6 API 更改

### 新功能

- `POST /containers/(id)/attach` 现在提供多路复用响应以允许从 stdout 拆分 stderr。这是通过在每次传输前添加一个标头来完成的。请参阅 `POST /containers/(id)/attach` 端点。WebSocket attach 未更改。请注意，先前 API 版本上的 attach 调用没有更改。Stdout 和 stderr 已合并。

## v1.5 API 更改

- `POST /images/create` 现在通过 `X-Registry-Auth` 标头接受通过 AuthConfig 对象的仓库凭据。
- `POST /images/(name)/push` 现在需要通过 `X-Registry-Auth` 而不是请求正文传递 `AuthConfig` 对象。
- `GET /containers/json` 更改了 Ports 条目的格式为字典列表，每个字典包含 PublicPort、PrivatePort 和 Type 以描述端口映射。

## v1.4 API 更改

- `POST /images/create` 现在在拉取仓库时并行下载所有镜像。
- `GET /containers/(id)/top` 现在接受 `ps` 参数，由 `docker top` 使用，例如，`docker top <container_id> aux`。
- `GET /events` 现在包括镜像的名称。

## v1.3 API 更改

- 添加 `GET /containers/(id)/top` 端点以列出容器内运行的进程。
- 添加 `GET /events` 端点以通过流式传输或通过轮询监视 docker 的事件。
- `GET /containers/json` 现在提供一个 `size=1` 选项以获取容器的大小。
- `POST /containers/<id>/start` 现在在启动调用时在 POST 正文中接受主机特定的配置（例如，绑定挂载）。
- `POST /build`：
  - 简化构建上下文的上传
  - 只需流式传输 tarball，而不是使用 4 个中间缓冲区进行多部分上传
  - 更简单，更少的内存使用，更少的磁盘使用和更快

> **警告**：
> `POST /build` 改进不向后兼容。1.3 之前的客户端将在 `POST /build` 上中断。

## v1.2 API 更改

- 身份验证配置现在由客户端处理，客户端必须在 `POST /images/(name)/push` 上将 authConfig 作为正文发送。
- `GET /auth` 现已弃用。
- `POST /auth` 现在只检查配置但不将其存储在服务器上
- `POST /images/<name>/delete` 现在仅在它有子镜像时取消标记镜像，并在有任何未标记的父镜像时删除所有未标记的父镜像。
- `POST /images/<name>/delete` 现在返回一个 JSON 结构，其中包含已删除/未标记的镜像列表。

## v1.1 API 更改

`POST /images/create`、`POST /images/(name)/insert` 和 `POST /images/(name)/push` 现在使用 JSON 流而不是 HTML 劫持，它看起来像这样：

    HTTP/1.1 200 OK
    Content-Type: application/json
    
    {"status":"Pushing..."}
    {"status":"Pushing", "progress":"1/? (n/a)"}
    {"error":"Invalid..."}
    ...

## v1.0 API 更改

初始版本（docker [v0.3.3](https://github.com/docker/docker/commit/822056094aa31c224e78cd568e02fe5458a0eecc)）
