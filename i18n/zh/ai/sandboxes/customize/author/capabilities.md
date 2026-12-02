---
title: 套件功能支持
description: 检查 Docker Sandboxes 在本地和云端支持哪些 v3 套件功能、它们的最低 sbx 版本以及影响套件作者的限制。
---

# 套件功能支持

> **可用性：** 早期访问

使用此参考检查 v3 套件是否可以在您的 Docker Sandboxes 版本上运行，以及它是否需要本地沙箱。按照每个功能链接查看 Docker Sandbox Kit Specification 中的设置和示例。

## 按功能支持

版本号标识支持该功能的第一个 `sbx` 版本，受表中限制的约束。有限支持意味着 Docker Sandboxes 仅应用功能的一部分。仅声明意味着 Docker Sandboxes 接受条目但不使用其命令。

表中的所有功能名称都有 `com.docker.sandbox/` 前缀。

| 功能 | 本地沙箱 | 云沙箱 | 限制 |
| --- | --- | --- | --- |
| [`agent-context@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/agent-context@1.md) | v0.45.0 | v0.45.0 | 代理说明在创建沙箱时应用。 |
| [`agent-context@2`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/agent-context@2.md) | v0.51.0 | 有限：v0.51.0 | 云沙箱在 `/home/agent` 中写入一个工作负载配置文件。混入使用工作负载的配置文件，不能指定 `directory`。不支持的必需配置文件阻止创建；可选的被跳过。 |
| [`agent-interactive-sessions@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/agent-interactive-sessions@1.md) | 不支持 | 不支持 | Docker Sandboxes 不使用这些会话命令。 |
| [`agent-sessions@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/agent-sessions@1.md) | 仅声明 | 仅声明 | 自 v0.45.0 起接受，但 Docker Sandboxes 不执行声明的会话命令。 |
| [`agent-skill@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/agent-skill@1.md) | v0.48.0 | 不支持 | 需要选定的 `agent-skills@1` 目的地。使用 `--skills=off` 时捆绑的技能仍然可用。 |
| [`agent-skills@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/agent-skills@1.md) | v0.45.0 | 不支持 | 本地沙箱挂载共享技能存储。从 v0.48.0 起，发现路径也接收捆绑的技能。 |
| [`credential@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/credential@1.md) | v0.45.0 | 有限：v0.45.0 | 在云沙箱中，作用域为安装的凭据在设置后仍然可用。 |
| [`git-identity@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/git-identity@1.md) | v0.48.0 | 不支持 | 需要主机 Git 配置中的 `user.name` 和 `user.email`。 |
| [`host-mount@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/host-mount@1.md) | v0.50.0 | 不支持 | 用户可以在创建时[选择主机目录](/ai/sandboxes/customize/use-kits#choose-directories-for-kit-host-mounts)。云沙箱拒绝必需条目并跳过可选条目。 |
| [`kit-registry@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/kit-registry@1.md) | v0.45.0 | 不支持 | 限于已批准的 OCI 构建器套件。本地和 Git 套件来源不接收注册表访问。 |
| [`lifecycle@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/lifecycle@1.md) | v0.45.0 | v0.45.0 | 本地启动钩子与代理一起运行，而不是阻止其启动。 |
| [`long-running@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/long-running@1.md) | v0.47.0 | 不支持 | 在最后一个会话断开后保持本地沙箱运行。 |
| [`network-policy@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/network-policy@1.md) | v0.45.0 | 有限：v0.45.0 | 云沙箱在设置后保留安装阶段的网络访问。 |
| [`network-policy@2`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/network-policy@2.md) | v0.45.0 | 有限：v0.45.0 | 云沙箱强制执行主机规则，但不强制执行 HTTP 方法或路径限制。安装阶段的访问在设置后保留。 |
| [`port@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/port@1.md) | v0.45.0 | 有限：v0.45.0 | 云沙箱仅公开 IPv4 TCP 端口。请参阅[端口地址族](#端口地址族)。 |
| [`privileged@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/privileged@1.md) | v0.48.0 | 不支持 | 被本地运行时接受，它在沙箱 VM 内以特权模式运行 Docker-in-Docker 容器。 |
| [`resources@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/resources@1.md) | 有限：v0.45.0 | 有限：v0.45.0 | 应用工作负载 CPU 和内存默认值。`gpu` 字段不选择 GPU；云创建拒绝必需的 GPU 请求。 |
| [`sbx@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/sbx@1.md) | v0.45.0 | v0.45.0 | Docker Sandboxes 使用工作负载命令启动代理。 |
| [`ssh-agent@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/ssh-agent@1.md) | v0.48.0 | 不支持 | 需要启用 SSH 代理转发并有可用的主机 SSH 代理。 |
| [`usb-device@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/usb-device@1.md) | 不支持 | 不支持 | 不支持套件请求 USB 设备访问。 |
| [`volume@1`](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/capabilities/com.docker.sandbox/volume@1.md) | v0.45.0 | 有限：v0.45.0 | 本地沙箱提供块存储或 tmpfs 并[在删除和重新创建时保留块卷](/ai/sandboxes/customize/use-kits#keep-kit-data-when-recreating-a-sandbox)。云沙箱在声明的路径上使用普通沙箱磁盘，包括 tmpfs 请求。 |

## 端口地址族

对于 v3 `port@1` 条目，`family` 选择用于发布端口的地址族：`ipv4`、`ipv6` 或两者都使用的 `dual`。如果没有套件指定族，端口默认为 IPv4，即使使用显式的 `transport: tcp`。当服务需要 IPv4 和 IPv6 客户端时，使用 `family: dual`。

当套件声明相同的端口和传输时，没有 `family` 的条目使用集中另一个套件指定的族。为该端口指定冲突族的套件不能一起使用。

云沙箱仅支持 IPv4 TCP 端口。它们拒绝必需的 `ipv6` 和 `dual` 条目并跳过可选条目。有关功能语法和示例，请按照表中的 `port@1` 规范链接。

## 功能组

Docker Sandboxes 在 `sbx` v0.48.0 及更高版本中支持功能组。仅当运行时可以提供组中的每个功能时才选择组。如果功能不可用，则完整跳过可选组，包括其网络规则、设置命令、生成的文件和代理说明。必需组中的不可用功能会阻止沙箱创建。

可用性还取决于主机：Git 身份需要配置的 `user.name` 和 `user.email`，SSH 代理访问需要启用转发的可用代理。有关语法和组合规则，请参阅上游[功能组定义](https://github.com/docker/sandbox-kit-spec/blob/main/docs/spec/SPEC-v3.md#711-capability-groups)。

## 需要沙箱创建的功能

在创建沙箱时包含需要以下设置的套件。`sbx kit add` 无法将这些设置应用于现有沙箱：

| 功能 | 需要创建的设置 |
| --- | --- |
| `credential@1` | 凭据路由和身份验证 |
| `kit-registry@1` | 访问套件注册表 |
| `long-running@1` | 在会话断开后保持沙箱运行 |
| `port@1` | 发布的端口 |
| `resources@1` | CPU 和内存分配 |
| `volume@1` | 块存储和 tmpfs 挂载 |
| `lifecycle@1` | 生成的 `files` 需要沙箱创建。Install 和 startup 钩子可以通过 `sbx kit add` 添加。 |
| `network-policy@1` 和 `network-policy@2` | 主机级拒绝规则需要沙箱创建。允许规则可以通过 `sbx kit add` 添加，`network-policy@2` 的 HTTP 方法和路径规则也可以。 |

`sbx kit add` 拒绝声明凭据、发布端口、资源设置、卷、生成的生命周期文件或主机级拒绝规则的套件。要使用这些套件，请删除并重新创建包含这些套件的沙箱。在删除之前保存您需要的沙箱中的任何工作。

技能发现路径（`agent-skills@1`）和捆绑技能（`agent-skill@1`）可以通过 `sbx kit add` 添加：该命令替换沙箱容器并应用更新的技能配置。
