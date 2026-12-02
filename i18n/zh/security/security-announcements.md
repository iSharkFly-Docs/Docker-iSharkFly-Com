---
title: Docker 安全公告
description: Docker 产品的安全公告，包括 Docker Desktop、Docker Sandboxes 和 Docker 官方镜像的 CVE 修复。
outline:
  - 2
  - 2
---

# Docker 安全公告

[订阅安全 RSS 源](https://docs.docker.com/security/security-announcements/index.xml)

## Docker Sandboxes 0.55.0 安全更新：CVE-2026-136998

Docker Sandboxes 0.55.0 修复了一个影响 0.43.0 至 0.55.0（不包括 0.55.0）版本的凭据泄露漏洞。

修改的第三方工具包可以重用先前批准的服务绑定，同时更改其凭据注入目标，导致主机代理将存储的提供商凭据发送到攻击者控制的主机。利用此漏洞需要用户先前批准该服务并随后启动修改后的工具包。

升级到 Docker Sandboxes [0.55.0](/ai/sandboxes/release-notes#0550) 或更高版本。

## Docker Desktop 4.97.0 安全更新：CVE-2026-114409

Docker Desktop 中的一个漏洞已在 10 月 26 日的 [4.97.0](/desktop/release-notes#4970) 版本中修复：

- 修复了 [CVE-2026-114409](https://www.cve.org/cverecord?id=CVE-2026-114409)，Docker Desktop 可能会以明文形式将第三方 API 密钥和 OAuth 访问令牌写入本地应用程序日志和诊断包中。这影响了 4.97.0 之前的 Docker Desktop 版本，是由 IPC 有效负载编辑不充分引起的。对这些文件具有读取权限的攻击者可以获取凭据。这些 OAuth 令牌不是 Docker 账户令牌。

  Docker Desktop 4.94.0 和 4.95.0 解决了已知的日志路径，但升级后可能仍然存在包含凭据的日志。Docker Desktop 4.97.0 修复了该问题，并包含对现有主机日志和崩溃转储的清理。

  如果您使用 Docker Desktop 4.96.x 或更早版本生成或共享了诊断包，或者在其他地方保留了 Docker Desktop 日志的副本，请删除或清理它们。

更新至 Docker Desktop [4.97.0](/desktop/release-notes#4970)。

## Docker Desktop 4.97.0 安全更新：CVE-2026-99999

Docker Desktop 中的一个漏洞已在 10 月 26 日的 [4.97.0](/desktop/release-notes#4970) 版本中修复：

- 修复了 [CVE-2026-99999](https://www.cve.org/cverecord?id=CVE-2026-99999)，这是一个内核漏洞，容器可以通过 TUN 或 `AF_PACKET` 利用错误的 IPv4 校验和元数据来破坏虚拟机的网络堆栈。

## Docker Sandboxes 对 eMudhra CA 泄露的响应

_最后更新时间：2026 年 10 月 21 日_

在 eMudhra 证书颁发机构泄露后，Docker 使用更新的 CA 证书重建了所有内置工具包的沙箱模板镜像。刷新缓存的镜像并更新现有沙箱以获得此保护。

2026 年 10 月 20 日，研究人员披露了八个 eMudhra 中间证书颁发机构的私钥泄露。拥有这些密钥的攻击者可以向仍然信任被泄露证书的客户端冒充网站或服务。有关详细信息，请参阅[事件报告](https://emudhra.we-have-a-problem.com/)。

仅更新 `sbx` CLI 不会更新现有的沙箱。

### 使用更新的镜像重新创建沙箱

使用 `--pull always` 重新创建每个沙箱，以获取更新的镜像，而不是重用缓存的副本。例如，对于 Codex 沙箱，在您的主机上运行以下命令：

```console
$ sbx stop <sandbox-name>
$ sbx rm <sandbox-name>
$ sbx create --name <sandbox-name> --pull always codex <workspace-path>
```

将 `codex` 替换为您的代理，并恢复创建沙箱时使用的任何选项，例如 `--clone` 或其他工具包。在删除沙箱之前，请从其内部保存您需要的任何文件，包括克隆模式下未推送的提交。删除沙箱会删除其文件系统。

从内置工具包创建其他沙箱时使用 `--pull always`。拉取更新的镜像不会更改已存在的沙箱。

### 在现有沙箱中更新 CA 证书

如果您需要保留现有沙箱，请更新其 `ca-certificates` 包。对于基于 Ubuntu 的 Docker 模板，在沙箱运行时在主机上运行以下命令：

```console
$ sbx exec <sandbox-name> -- sudo apt-get update
$ sbx exec <sandbox-name> -- sudo apt-get install --only-upgrade -y ca-certificates
```

更新后重启沙箱中的应用程序。捆绑自己的 CA 证书的工具也可能需要更新。请参阅事件报告的[已修补软件版本](https://emudhra.we-have-a-problem.com/#developers)。对于自定义模板，使用基础发行版的安全更新来更新信任存储，并在创建更多沙箱之前重建镜像。

## Docker Sandboxes 0.42.0 安全更新：CVE-2026-77179 和 CVE-2026-79994

Docker Sandboxes 中的两个漏洞已在 9 月 7 日的 [0.42.0](/ai/sandboxes/release-notes#0420) 版本中修复：

- 修复了 [CVE-2026-77179](https://www.cve.org/cverecord?id=CVE-2026-77179)，macOS 上的 virtio-fs 主机服务器在从存储的路径重新打开已取消链接的文件时会跟随符号链接。恶意客户端可以用符号链接替换父目录，逃离共享工作空间，并以 VMM 用户身份读取或修改任意主机文件，可能导致主机上的代码执行。影响 macOS 上的 0.28.0 至 0.42.0（不包括 0.42.0）版本。[严重]
- 修复了 [CVE-2026-79994](https://www.cve.org/cverecord?id=CVE-2026-79994)，客户端到主机的 Unix 域套接字中继检查套接字路径是否在授权工作空间内，但使用路径名重新连接。恶意客户端可以在检查和连接之间用符号链接替换中间目录，导致主机连接到共享工作空间外的任意 `AF_UNIX` 套接字，并暴露该套接字提供的数据或主机端功能。影响 0.37.0 至 0.42.0（不包括 0.42.0）版本。[高]

如果您无法更新到 [0.42.0](/ai/sandboxes/release-notes#0420) 或更高版本，请使用[克隆模式](/ai/sandboxes/usage#clone-mode)并避免添加读写主机挂载。

## Docker Desktop 4.86.0 安全更新：CVE-2026-17106

Docker Desktop 中的一个漏洞已在 8 月 10 日的 [4.86.0](/desktop/release-notes#4860) 版本中修复：

- 修复了 CVE-2026-17106，`docker container cp` 中的目标逃逸缺陷。

## Docker Desktop 4.71.0 安全更新：CVE-2026-5843

Docker Desktop 中的一个漏洞已在 4 月 27 日的 [4.71.0](/desktop/release-notes#4710) 版本中修复：

- 修复了 [CVE-2026-5843](https://www.cve.org/cverecord?id=CVE-2026-5843)，Docker Model Runner MLX 推理后端中的容器到主机代码执行。

## Docker Desktop 4.68.0 安全更新：CVE-2026-5817

Docker Desktop 中的一个漏洞已在 4 月 7 日的 [4.68.0](/desktop/release-notes#4680) 版本中修复：

- 修复了 [CVE-2026-5817](https://www.cve.org/cverecord?id=CVE-2026-5817)，Docker Model Runner vllm-metal 推理后端中的容器到主机代码执行。

## Docker Desktop 4.67.0 安全更新：CVE-2026-33990

Docker Desktop 中的一个漏洞已在 3 月 30 日的 [4.67.0](/desktop/release-notes#4670) 版本中修复：

- 修复了 [CVE-2026-33990](https://www.cve.org/cverecord?id=CVE-2026-33990)，Docker Model Runner OCI Registry Client 中的 SSRF。

## Docker Desktop 4.62.0 安全更新：CVE-2026-28400

Docker Desktop 中的一个漏洞已在 2 月 23 日的 [4.62.0](/desktop/release-notes#4620) 版本中修复：

- 修复了 [CVE-2026-28400](https://www.cve.org/cverecord?id=CVE-2026-28400)，Docker Model Runner 中的运行时标志注入。

## Docker Desktop 4.62.0 安全更新：CVE-2026-2664

Docker Desktop 中的一个漏洞已在 2 月 23 日的 [4.62.0](/desktop/release-notes#4620) 版本中修复：

- 修复了 [CVE-2026-2664](https://www.cve.org/cverecord?id=CVE-2026-2664)，gRPC-FUSE 内核模块中的越界读取。

## Docker Desktop 4.54.0 安全更新：CVE-2025-13743

Docker Desktop 中的一个漏洞已在 12 月 4 日的 [4.54.0](/desktop/release-notes#4540) 版本中修复：

- 修复了 [CVE-2025-13743](https://www.cve.org/cverecord?id=CVE-2025-13743)，发现 Docker Desktop 诊断包由于错误对象序列化在日志输出中包含过期的 Hub PAT。

## Docker Desktop 4.49.0 安全更新：CVE-2025-9164

Windows 版 Docker Desktop 中的一个漏洞已在 10 月 23 日的 [4.49.0](/desktop/release-notes#4490) 版本中修复：

- 修复了 [CVE-2025-9164](https://www.cve.org/cverecord?id=CVE-2025-9164)，Windows 版 Docker Desktop 安装程序由于不安全的 DLL 搜索顺序容易受到 DLL 劫持攻击。安装程序在检查系统目录之前会在用户的下载文件夹中搜索所需的 DLL，允许通过放置恶意 DLL 来提升本地权限。

## Docker Desktop 4.47.0 安全更新：CVE-2025-10657

Docker Desktop 中的一个漏洞已在 9 月 25 日的 [4.47.0](/desktop/release-notes#4470) 版本中修复：

- 修复了 [CVE-2025-10657](https://www.cve.org/CVERecord?id=CVE-2025-10657)，仅在 Docker Desktop 4.46.0 中增强容器隔离 [Docker Socket 命令限制](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/config#command-restrictions)功能未正常工作（其配置被忽略）。

## Docker Desktop 4.44.3 安全更新：CVE-2025-9074

_最后更新时间：2025 年 8 月 20 日_

Docker Desktop 中的一个漏洞已在 8 月 20 日的 [4.44.3](/desktop/release-notes#4443) 版本中修复：

- 修复了 [CVE-2025-9074](https://www.cve.org/CVERecord?id=CVE-2025-9074)，在 Docker Desktop 上运行的恶意容器可以访问 Docker Engine 并启动其他容器，而无需挂载 Docker socket。这可能允许未经授权访问主机系统上的用户文件。增强容器隔离（ECI）无法缓解此漏洞。

## Docker Desktop 4.44.0 安全更新：CVE-2025-23266

_最后更新时间：2025 年 7 月 31 日_

Docker 知悉 [CVE-2025-23266](https://nvd.nist.gov/vuln/detail/CVE-2025-23266)，这是一个影响 CDI 模式下 1.17.7 及以下版本 NVIDIA Container Toolkit 的严重漏洞。Docker Desktop 包含不受影响的 1.17.8 版本。但是，如果手动启用了 CDI 模式，捆绑了早期工具包版本的旧版本 Docker Desktop 可能会受到影响。升级到 Docker Desktop 4.44 或更高版本以确保您使用的是修补版本。

## Docker Desktop 4.43.0 安全更新：CVE-2025-6587

_最后更新时间：2025 年 7 月 3 日_

Docker Desktop 中的一个漏洞已在 7 月 3 日的 [4.43.0](/desktop/release-notes#4430) 版本中修复：

- 修复了 [CVE-2025-6587](https://www.cve.org/CVERecord?id=CVE-2025-6587)，敏感的系统环境变量被包含在 Docker Desktop 诊断日志中，可能导致密钥泄露。

## Docker Desktop 4.41.0 安全更新：CVE-2025-3224、CVE-2025-4095 和 CVE-2025-3911

_最后更新时间：2025 年 5 月 15 日_

Docker Desktop 中的三个漏洞已在 4 月 28 日的 [4.41.0](/desktop/release-notes#4410) 版本中修复。

- 修复了 [CVE-2025-3224](https://www.cve.org/CVERecord?id=CVE-2025-3224)，允许有权访问用户机器的攻击者在 Docker Desktop 更新时执行权限提升。
- 修复了 [CVE-2025-4095](https://www.cve.org/CVERecord?id=CVE-2025-4095)，使用 MacOS 配置文件时未强制执行注册表访问管理（RAM）策略，允许用户从未批准的注册表拉取镜像。
- 修复了 [CVE-2025-3911](https://www.cve.org/CVERecord?id=CVE-2025-3911)，允许对用户机器具有读取权限的攻击者从 Docker Desktop 日志文件中获取敏感信息，包括为运行容器配置的环境变量。

更新至 Docker Desktop [4.41.0](/desktop/release-notes#4410)。

## Docker Desktop 4.34.2 安全更新：CVE-2024-8695 和 CVE-2024-8696

_最后更新时间：2024 年 9 月 13 日_

[Cure53](https://cure53.de/) 报告了 Docker Desktop 中与 Docker Extensions 相关的两个远程代码执行（RCE）漏洞，已在 9 月 12 日的 [4.34.2](/desktop/release-notes#4342) 版本中修复。

- [CVE-2024-8695](https://www.cve.org/cverecord?id=CVE-2024-8695)：Docker Desktop 4.34.2 之前版本中的恶意扩展可能通过精心制作的扩展描述/更新日志滥用远程代码执行（RCE）漏洞。[严重]
- [CVE-2024-8696](https://www.cve.org/cverecord?id=CVE-2024-8696)：Docker Desktop 4.34.2 之前版本中的恶意扩展可能通过精心制作的扩展发布者 URL/附加 URL 滥用远程代码执行（RCE）漏洞。[高]

在扩展市场中未发现利用这些漏洞的现有扩展。Docker 团队将密切监控并认真审查任何发布新扩展的请求。

更新至 Docker Desktop [4.34.2](/desktop/release-notes#4342)。如果您无法立即更新，可以[禁用 Docker Extensions](/extensions/settings-feedback#turn-on-or-turn-off-extensions)作为解决方法。

## 强制执行 SSO 时在 CLI 上弃用密码登录

_最后更新时间：2024 年 7 月_

当首次引入 [SSO 强制执行](/security/authentication/single-sign-on/connect)时，Docker 提供了一个宽限期，以便在对 Docker Hub 进行身份验证时继续在 Docker CLI 上使用密码。这样做是为了让组织可以采用 SSO 强制执行。建议配置 SSO 的管理员鼓励使用 CLI 的用户[切换到个人访问令牌](/security/authentication/single-sign-on/#prerequisites)，以预期此宽限期结束。

2024 年 9 月 16 日，宽限期结束，当强制执行 SSO 时，密码无法再通过 Docker CLI 对 Docker Hub 进行身份验证。受影响的用户必须切换到使用 PAT 才能继续登录。

这一弃用是朝着为开发人员和组织提供安全体验迈出的一步。

## SOC 2 Type 2 认证和 ISO 27001 认证

_最后更新时间：2024 年 6 月_

Docker 获得了 SOC 2 Type 2 认证和 ISO 27001 认证，没有例外或重大不合规项。

安全是 Docker 运营、使命和公司战略的一部分。Docker 的产品是用户社区的核心，SOC 2 Type 2 认证和 ISO 27001 认证证明了 Docker 对安全的持续承诺。

有关更多信息，请参阅[博客公告](https://www.docker.com/blog/docker-announces-soc-2-type-2-attestation-iso-27001-certification/)。

## Docker 安全公告：runc、BuildKit 和 Moby 中的多个漏洞

_最后更新时间：2024 年 2 月 2 日_

Docker 优先考虑其软件的安全性和完整性以及用户的信任。Snyk Labs 的安全研究人员识别并报告了容器生态系统中的四个安全漏洞。其中一个漏洞 [CVE-2024-21626](https://scout.docker.com/v/CVE-2024-21626) 涉及 runc 容器运行时，另外三个影响 BuildKit（[CVE-2024-23651](https://scout.docker.com/v/CVE-2024-23651)、[CVE-2024-23652](https://scout.docker.com/v/CVE-2024-23652) 和 [CVE-2024-23653](https://scout.docker.com/v/CVE-2024-23653)）。Docker 与报告者和开源维护者合作，协调并实施了修复。

Docker 于 1 月 31 日发布了 runc、BuildKit 和 Moby 的修补版本，并于 2 月 1 日发布了 Docker Desktop 的更新以解决这些漏洞。最新的 BuildKit 和 Moby 版本还包括对 [CVE-2024-23650](https://scout.docker.com/v/CVE-2024-23650) 和 [CVE-2024-24557](https://scout.docker.com/v/CVE-2024-24557) 的修复，这些漏洞分别由独立研究人员和 Docker 的内部研究计划发现。

|                        | 受影响版本              |
| :--------------------- | :---------------------- |
| `runc`                 | <= 1.1.11               |
| `BuildKit`             | <= 0.12.4               |
| `Moby (Docker Engine)` | <= 25.0.1 和 <= 24.0.8  |
| `Docker Desktop`       | <= 4.27.0               |

### 如果我使用的是受影响的版本，我该怎么办？

如果您使用的是受影响的 runc、BuildKit、Moby 或 Docker Desktop 版本，请确保更新到以下表格中链接的最新版本：

|                        | 修补版本                                                                                                                          |
| :--------------------- | :-------------------------------------------------------------------------------------------------------------------------------- |
| `runc`                 | >= [1.1.12](https://github.com/opencontainers/runc/releases/tag/v1.1.12)                                                          |
| `BuildKit`             | >= [0.12.5](https://github.com/moby/buildkit/releases/tag/v0.12.5)                                                                |
| `Moby (Docker Engine)` | >= [25.0.2](https://github.com/moby/moby/releases/tag/v25.0.2) 和 >= [24.0.9](https://github.com/moby/moby/releases/tag/v24.0.9) |
| `Docker Desktop`       | >= [4.27.1](/desktop/release-notes#4271)                                                                                          |

如果您无法立即更新到不受影响的版本，请遵循以下最佳实践以降低风险：

- 仅使用受信任的 Docker 镜像（例如 [Docker 官方镜像](/docker-hub/image-library/trusted-content#docker-official-images)）。
- 不要从不受信任的源或不受信任的 Dockerfile 构建 Docker 镜像。
- 如果您是使用 Docker Desktop 的 Docker Business 客户且无法更新到 v4.27.1，请确保启用[加固 Docker Desktop](/desktop/enterprise/hardened-desktop/) 功能，例如：
  - [增强容器隔离](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/)，可在从恶意镜像运行容器时减轻 CVE-2024-21626 的影响。
  - [镜像访问管理](/desktop/enterprise/hardened-desktop/image-access-management)和[注册表访问管理](/desktop/enterprise/hardened-desktop/registry-access-management)，使组织可以控制用户可以访问的镜像和仓库。
- 对于 CVE-2024-23650、CVE-2024-23651、CVE-2024-23652 和 CVE-2024-23653，避免使用来自不受信任源的 BuildKit 前端。前端镜像通常在 Dockerfile 的 #syntax 行中指定，或者在使用 `buildctl build` 命令时使用 `--frontend` 标志指定。
- 要缓解 CVE-2024-24557，请确保在构建镜像时使用 BuildKit 或禁用缓存。从 CLI 可以通过 `DOCKER_BUILDKIT=1` 环境变量（如果安装了 Buildx 插件，则 Moby >= v23.0 的默认值）或 `--no-cache` 标志来实现。如果您直接使用 HTTP API 或通过客户端使用，可以通过将 `nocache` 设置为 `true` 或将 `version` 设置为 `2` 来为 [/build API 端点](/reference/api/engine/version/v1.44#tag/Image/operation/ImageBuild)实现相同的效果。

### 技术细节和影响

#### CVE-2024-21626（高）

在 runc v1.1.11 及更早版本中，由于某些泄露的文件描述符，攻击者可以通过导致新生成的容器进程（来自 `runc exec`）在主机文件系统命名空间中具有工作目录，或者通过诱骗用户运行恶意镜像并允许容器进程通过 `runc run` 访问主机文件系统来访问主机文件系统。攻击也可以调整为覆盖半任意的主机二进制文件，从而允许完全的容器逃逸。请注意，当使用更高级别的运行时（例如 Docker 或 Kubernetes）时，可以通过运行恶意容器镜像而无需额外配置，或者在启动容器时传递特定的 workdir 选项来利用此漏洞。在 Docker 的情况下，该漏洞也可以从 Dockerfile 内部利用。

_该问题已在 runc v1.1.12 中修复。_

#### CVE-2024-23651（高）

在 BuildKit <= v0.12.4 中，并行运行的两个恶意构建步骤共享具有子路径的相同缓存挂载可能会导致竞争条件，从而使主机系统的文件可供构建容器访问。这只会在用户尝试构建恶意项目的 Dockerfile 时发生。

_该问题已在 BuildKit v0.12.5 中修复。_

#### CVE-2024-23652（高）

在 BuildKit <= v0.12.4 中，使用 `RUN --mount` 的恶意 BuildKit 前端或 Dockerfile 可能会欺骗删除为挂载点创建的空文件的功能，从而从容器中删除主机系统外的文件。这只会在用户使用恶意 Dockerfile 时发生。

_该问题已在 BuildKit v0.12.5 中修复。_

#### CVE-2024-23653（高）

除了将容器作为构建步骤运行之外，BuildKit 还提供了用于基于构建镜像运行交互式容器的 API。在 BuildKit <= v0.12.4 中，可以使用这些 API 要求 BuildKit 以提升的权限运行容器。通常，只有在 buildkitd 配置和初始化构建请求的用户都允许的情况下启用特殊的 `security.insecure` 权限时，才允许运行此类容器。

_该问题已在 BuildKit v0.12.5 中修复。_

#### CVE-2024-23650（中等）

在 BuildKit <= v0.12.4 中，恶意的 BuildKit 客户端或前端可能会制作导致 BuildKit 守护程序因 panic 而崩溃的请求。

_该问题已在 BuildKit v0.12.5 中修复。_

#### CVE-2024-24557（中等）

在 Moby <= v25.0.1 和 <= v24.0.8 中，如果镜像是 FROM scratch 构建的，经典构建器缓存系统容易受到缓存中毒的影响。此外，对某些指令（最重要的是 `HEALTHCHECK` 和 `ONBUILD`）的更改不会导致缓存未命中。了解某人正在使用的 Dockerfile 的攻击者可以通过让他们拉取特制镜像来毒化他们的缓存，该镜像将被视为某些构建步骤的有效缓存候选项。

_该问题已在 Moby >= v25.0.2 和 >= v24.0.9 中修复。_

### Docker 产品如何受到影响？

#### Docker Desktop

Docker Desktop v4.27.0 及更早版本受到影响。Docker Desktop v4.27.1 于 2 月 1 日发布，包括 runc、BuildKit 和 dockerd 二进制文件补丁。除了更新到这个新版本外，仅在构建中使用受信任的 Docker 镜像和 Dockerfile。

与往常一样，您应该在更新之前检查您的操作系统的 Docker Desktop 系统要求（[Windows](/desktop/setup/install/windows-install#system-requirements)、[Linux](/desktop/setup/install/linux/#general-system-requirements)、[Mac](/desktop/setup/install/mac-install#system-requirements)）以确保完全兼容。

#### Docker Build Cloud

任何新的 Docker Build Cloud 构建器实例都将使用最新的 Docker Engine 和 BuildKit 版本进行配置，因此不会受到这些 CVE 的影响。对现有 Docker Build Cloud 构建器的更新也已推出。

_其他 Docker 产品不受这些漏洞影响。_

### 公告链接

- Runc
  - [CVE-2024-21626](https://github.com/opencontainers/runc/security/advisories/GHSA-xr7r-f8xq-vfvv)
- BuildKit
  - [CVE-2024-23650](https://github.com/moby/buildkit/security/advisories/GHSA-9p26-698r-w4hx)
  - [CVE-2024-23651](https://github.com/moby/buildkit/security/advisories/GHSA-m3r6-h7wv-7xxv)
  - [CVE-2024-23652](https://github.com/moby/buildkit/security/advisories/GHSA-4v98-7qmw-rqr8)
  - [CVE-2024-23653](https://github.com/moby/buildkit/security/advisories/GHSA-wr6v-9f75-vh2g)
- Moby
  - [CVE-2024-24557](https://github.com/moby/moby/security/advisories/GHSA-xw73-rw38-6vjc)

## Text4Shell CVE-2022-42889

_最后更新时间：2022 年 10 月_

[CVE-2022-42889](https://nvd.nist.gov/vuln/detail/CVE-2022-42889) 已在流行的 Apache Commons Text 库中发现。该库的版本高达但不包括 1.10.0 受此漏洞影响。

更新到最新版本的 [Apache Commons Text](https://commons.apache.org/proper/commons-text/download_text.cgi)。

### 在 Docker Hub 上扫描镜像

在 2021 年 10 月 21 日 1200 UTC 之后触发的 Docker Hub 安全扫描现在可以正确识别 Text4Shell CVE。在此日期之前的扫描当前不反映此漏洞的状态。通过将新镜像推送到 Docker Hub 来触发扫描，以查看漏洞报告中 Text4Shell CVE 的状态。有关详细说明，请参阅[在 Docker Hub 上扫描镜像](/docker-hub/repos/manage/vulnerability-scanning)。

### 受 CVE-2022-42889 影响的 Docker 官方镜像

许多 [Docker 官方镜像](/docker-hub/image-library/trusted-content#docker-official-images)包含易受攻击的 Apache Commons Text 版本。以下列出可能包含易受攻击的 Apache Commons Text 版本的 Docker 官方镜像：

- [bonita](https://hub.docker.com/_/bonita)
- [Couchbase](https://hub.docker.com/_/couchbase)
- [Geonetwork](https://hub.docker.com/_/geonetwork)
- [neo4j](https://hub.docker.com/_/neo4j)
- [sliverpeas](https://hub.docker.com/_/sliverpeas)
- [solr](https://hub.docker.com/_/solr)
- [xwiki](https://hub.docker.com/_/xwiki)

Docker 将这些镜像中的 Apache Commons Text 更新到最新版本。这些镜像中的一些可能由于其他原因不受影响。还请查看上游网站上发布的指南。

## Log4j 2 CVE-2021-44228

_最后更新时间：2021 年 12 月_

Log4j 2 中的 [Log4j 2 CVE-2021-44228](https://nvd.nist.gov/vuln/detail/CVE-2021-44228) 漏洞是一个常见的 Java 日志库，允许远程代码执行，通常来自攻击者可访问的上下文。例如，它在 Minecraft 服务器中被发现，允许将命令键入聊天日志，因为这些命令随后会发送到记录器。这使它成为一个严重的漏洞，因为日志库被如此广泛使用，并且可能很容易被利用。许多开源维护者正在努力修复和更新软件生态系统。

易受攻击的 Log4j 2 版本是 2.0 到 2.14.1（包括）版本。第一个修复版本是 2.15.0。如果可以，请更新到[最新版本](https://logging.apache.org/log4j/2.x/download.html)。如果您使用的版本早于 2.0，您也不会受到影响。

如果您使用这些版本，您可能不会受到影响，因为您的配置可能已经缓解了这个问题，或者您记录的内容可能不包括任何用户输入。然而，如果不详细了解所有可能记录的代码路径以及它们可能从何处获取输入，这可能很难验证。因此，您可能希望升级所有使用易受攻击版本的代码。

> CVE-2021-45046
>
> 作为 [CVE-2021-44228](https://nvd.nist.gov/vuln/detail/CVE-2021-44228) 的更新，2.15.0 版本中的修复不完整。已经识别出其他问题，并通过 [CVE-2021-45046](https://nvd.nist.gov/vuln/detail/CVE-2021-45046) 和 [CVE-2021-45105](https://nvd.nist.gov/vuln/detail/CVE-2021-45105) 进行跟踪。为了更完整地修复此漏洞，请在可能的情况下更新到 2.17.0。

### 在 Docker Hub 上扫描镜像

在 2021 年 12 月 13 日 1700 UTC 之后触发的 Docker Hub 安全扫描现在可以正确识别 Log4j 2 CVE。在此日期之前的扫描当前不反映此漏洞的状态。通过将新镜像推送到 Docker Hub 来触发扫描，以查看漏洞报告中 Log4j 2 CVE 的状态。有关详细说明，请参阅[在 Docker Hub 上扫描镜像](/docker-hub/repos/manage/vulnerability-scanning)。

## 受 Log4j 2 CVE 影响的 Docker 官方镜像

_最后更新时间：2021 年 12 月_

许多 [Docker 官方镜像](/docker-hub/image-library/trusted-content#docker-official-images)包含易受攻击的 Log4j 2 CVE-2021-44228 版本。以下表格列出可能包含易受攻击的 Log4j 2 版本的 Docker 官方镜像。Docker 将这些镜像中的 Log4j 2 更新到最新版本。这些镜像中的一些可能由于其他原因不受影响。还请查看上游网站上发布的指南。

| 仓库                                                    | 修补版本                       | 其他文档                                                                                                                |
| :------------------------------------------------------ | :----------------------------- | :---------------------------------------------------------------------------------------------------------------------- |
| [couchbase](https://hub.docker.com/_/couchbase)         | 7.0.3                          | [Couchbase 博客](https://blog.couchbase.com/what-to-know-about-the-log4j-vulnerability-cve-2021-44228/)                 |
| [Elasticsearch](https://hub.docker.com/_/elasticsearch) | 6.8.22, 7.16.2                 | [Elasticsearch 公告](https://www.elastic.co/blog/new-elasticsearch-and-logstash-releases-upgrade-apache-log4j2)         |
| [Flink](https://hub.docker.com/_/flink)                 | 1.11.6, 1.12.7, 1.13.5, 1.14.2 | [Flink 关于 Log4j CVE 的建议](https://flink.apache.org/2021/12/10/log4j-cve.html)                                      |
| [Geonetwork](https://hub.docker.com/_/geonetwork)       | 3.10.10                        | [Geonetwork GitHub 讨论](https://github.com/geonetwork/core-geonetwork/issues/6076)                                    |
| [lightstreamer](https://hub.docker.com/_/lightstreamer) | 等待信息                       | 等待信息                                                                                                                |
| [logstash](https://hub.docker.com/_/logstash)           | 6.8.22, 7.16.2                 | [Elasticsearch 公告](https://www.elastic.co/blog/new-elasticsearch-and-logstash-releases-upgrade-apache-log4j2)         |
| [neo4j](https://hub.docker.com/_/neo4j)                 | 4.4.2                          | [Neo4j 公告](https://community.neo4j.com/t/log4j-cve-mitigation-for-neo4j/48856)                                        |
| [solr](https://hub.docker.com/_/solr)                   | 8.11.1                         | [Solr 安全新闻](https://solr.apache.org/security.html#apache-solr-affected-by-apache-log4j-cve-2021-44228)             |
| [sonarqube](https://hub.docker.com/_/sonarqube)         | 8.9.5, 9.2.2                   | [SonarQube 公告](https://community.sonarsource.com/t/sonarqube-sonarcloud-and-the-log4j-vulnerability/54721)           |
| [storm](https://hub.docker.com/_/storm)                 | 等待信息                       | 等待信息                                                                                                                |

> [!NOTE]
>
> 尽管某些扫描器可能会将 [xwiki](https://hub.docker.com/_/xwiki) 镜像检测为易受攻击，但作者认为这些镜像不会受到 Log4j 2 CVE 的影响，因为 API jar 不包含该漏洞。[Nuxeo](https://hub.docker.com/_/nuxeo) 镜像已弃用，不会更新。
