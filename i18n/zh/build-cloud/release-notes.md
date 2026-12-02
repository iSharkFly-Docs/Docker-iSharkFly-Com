---
title: Docker Build Cloud 发行说明
description: 了解 Docker Build Cloud 的最新功能
---

# Docker Build Cloud 发行说明

此页面包含有关 Docker Build Cloud 版本中的新功能、改进、已知问题和错误修复的信息。

## 2026-09-14

### 增强功能

- 云构建器现在运行 BuildKit v0.33.0，从 v0.32.2 升级。显著变化：

  - 导出证明（例如 SBOM）的最大大小从 40 MiB 增加到 80 MiB。SBOM 超过先前限制的构建会失败，错误以 `sbom.spdx.json exceeds 41943040 bytes` 结尾。
  - 内置 Dockerfile 前端更新到 [v1.27.0](https://github.com/moby/buildkit/releases/tag/dockerfile%2F1.27.0)。
    这仅影响未使用 `# syntax=` 指令固定前端的构建。
  - 嵌入在 HTTP 源 URL 和 Git 包检出中的凭据现在从构建进度输出和错误消息的更多位置中编辑。
    使用 [构建密钥](/build/building/secrets) 传递凭据的构建不受影响。
  - Git 建议消息，例如分离的 `HEAD` 指导，不再在 Git 上下文和 `ADD` Git 源的构建输出中显示。要再次显示它们，请设置构建参数 `BUILDKIT_GIT_ADVICE=1`。

  有关完整的更改列表，请参阅 [BuildKit 发行说明](https://github.com/moby/buildkit/releases/tag/v0.33.0)。

- Docker Build Cloud 已针对 Buildx v0.37.0 进行验证，从 v0.36.1 升级。Buildx 与 Docker Desktop 和 Docker Engine 一起分发，而不是与 Docker Build Cloud 一起分发，因此您的客户端版本取决于您如何安装 Docker。有关客户端更改，请参阅 [Buildx 发行说明](https://github.com/docker/buildx/releases)。

### 错误修复

- 修复了在运行使用远程缓存的并发构建时可能出现的包含 `no active session for` 的错误。
- 修复了可能出现的 `failed to apply diffs: snapshot does not exist` 错误。
- 修复了远程缓存导出器可能静默删除的缓存链接。

## 2026-08-18

### 增强功能

- 云构建器现在运行 BuildKit v0.32.2，从 v0.32.1 升级。此版本恢复了 v0.32.1 的解决方法，该解决方法仅在推送其引用的镜像清单之后才推送每个证明清单。BuildKit 再次遵循 OCI 分发规范，该规范允许在其主题之前推送引用者。如果您的仓库拒绝其主题尚不存在的清单，请使用 `--output type=image,oci-artifact=false` 进行构建。有关详细信息，请参阅 [BuildKit 发行说明](https://github.com/moby/buildkit/releases/tag/v0.32.2)。

- Docker Build Cloud 已针对 Buildx v0.36.1 进行验证，从 v0.36.0 升级。有关客户端更改，请参阅 [Buildx 发行说明](https://github.com/docker/buildx/releases)。

## 2026-08-03

### 增强功能

- 云构建器现在运行 BuildKit v0.32.1，从 v0.20.0 升级。这跨越了十二个次要 BuildKit 版本的新构建功能、性能改进和错误修复。有关完整的更改列表，请参阅 [BuildKit 发行说明](https://github.com/moby/buildkit/releases)。

  此范围包括对默认行为的以下更改。每个更改都是您使用 `--output` 传递的 [导出器属性](/build/exporters/image-registry)，或您使用 `--attest` 传递的 [证明属性](/build/metadata/attestations/)：

  - 镜像结果现在默认使用 OCI 媒体类型。如果您的仓库不支持 OCI 媒体类型，请使用 `--output type=image,oci-mediatypes=false` 进行构建。将此视为临时措施，直到您的仓库支持 OCI 媒体类型。
  - 证明现在默认使用 OCI 工件描述符。如果您的仓库不支持 OCI 工件，请使用 `--output type=image,oci-artifact=false` 进行构建。请注意，该属性是单数。
  - [来源证明](/build/metadata/attestations/slsa-provenance) 现在默认为 SLSA v1 而不是 v0.2，这会更改谓词类型和模式。如果您在 CI 流水线中验证来源，请在下次构建之前确认您的验证器支持 SLSA v1 谓词。
    不识别新谓词类型的验证器可能会报告未找到证明，而不是完全失败，这可能会静默削弱供应链检查。要在更新工具时保留以前的格式，请使用 `--attest type=provenance,version=v0.2` 进行构建。

- Docker Build Cloud 已针对 Buildx v0.36.0 进行验证，从 v0.21.0 升级。Buildx 是您用来构建的客户端，它与 Docker Desktop 和 Docker Engine 一起分发，而不是与 Docker Build Cloud 一起分发，因此您的客户端版本取决于您如何安装 Docker。有关使用云构建器构建时可用的客户端功能，请参阅 [Buildx 发行说明](https://github.com/docker/buildx/releases)。

## 2025-12-19

### 错误修复

- 修复了使用云构建器构建 [Docker 加固镜像](/dhi/) 时的错误。
- 修复了传输大量数据时因 gRPC 消息大小错误而导致构建失败的问题。
- 修复了拉取镜像时出现的 500 错误，这些镜像的证明或签名通过 OCI 引用者回退解析，当仓库不直接实现引用者 API 时使用该回退。

## 2025-06-04

### 增强功能

- 构建超时现在由您的订阅计划确定，而不是由应用于每个构建的单个固定限制确定。

## 2025-04-29

### 增强功能

- 改进了构建错误消息。由 Dockerfile 或构建上下文引起的失败现在报告为构建错误，而不是内部错误。这包括拒绝的基础镜像拉取、无效的阶段名称以及无效的 `chmod` 和 `mkdir` 目标。

## 2025-04-09

### 增强功能

- 添加了涵盖组织中所有构建的合并云使用报告。

## 2025-03-05

### 增强功能

- 构建使用报告现在支持自定义日期范围。

## 2025-02-24

### 新功能

添加了一个新的 **构建设置** 页面，您可以在其中为组织中的云构建器配置磁盘分配、私有资源访问和防火墙设置。这些配置有助于优化存储、启用对私有仓库的访问以及保护出站网络流量。
