---
title: 策略评估
description: |-
  Docker Scout 中的策略评估允许你为工件定义供应链规则
  并评估镜像合规性
---

# 策略评估

Docker Scout 中的策略评估允许你为工件定义供应链规则，并使用 `docker scout policy` 命令评估合规性。可以在本地、CI 管道中运行评估，使用自定义 Rego 策略或使用 OCI 包。请参阅[评估策略](/scout/policy/local)。

## 策略评估的工作原理

当你运行 `docker scout policy` 时，CLI 会将镜像索引为 SBOM，并使用 CVE 和 VEX 数据对其进行丰富。然后在进程内针对这些数据评估每个配置的策略。不会向 Scout 服务发送任何数据，对于大多数用例不需要组织。

策略定义了工件应满足的镜像质量标准。例如，**无 copyleft 许可证**策略会标记任何包含在 copyleft 许可证下分发的软件包的镜像。如果镜像包含这样的软件包，则不符合该策略。

## 策略类型

Docker Scout 包含以下内置策略类型：

- [基于严重性的漏洞](#severity-based-vulnerability)
- [无 copyleft 许可证](#no-copyleft-licenses)
- [无过期基础镜像](#no-outdated-base-images)
- [高知名度漏洞](#high-profile-vulnerabilities)
- [供应链证明](#supply-chain-attestations)
- [默认非 root 用户](#default-non-root-user)
- [已批准的基础镜像](#approved-base-images)

有关每种策略类型的配置选项，请参阅[评估策略](/scout/policy/local#configure-built-in-policies)。

<!-- vale Docker.HeadingSentenceCase = NO -->

### 基于严重性的漏洞

**基于严重性的漏洞**策略类型检查你的工件是否暴露于已知漏洞。默认情况下，它会标记有修复版本可用的关键和高严重性漏洞。

可配置的参数包括严重性级别、新披露 CVE 的宽限期、仅修复过滤和软件包类型过滤。

### 无 copyleft 许可证

**无 copyleft 许可证**策略类型检查你的镜像是否包含在不适当许可证下分发的软件包。你可以配置要标记的许可证列表，并添加软件包级别的异常。

### 无过期基础镜像

**无过期基础镜像**策略类型检查你使用的基础镜像是否是最新的。如果你构建的标签指向的摘要与你正在使用的不同，则镜像不合规。

你的镜像需要出处证明才能成功评估此策略。有关更多信息，请参阅[无基础镜像数据](#no-base-image-data)。

### 高知名度漏洞

**高知名度漏洞**策略类型检查你的镜像是否包含来自[广泛认可的高影响 CVE 精选列表](/scout/policy/local#default-high-profile-cves)的漏洞，包括 Log4Shell、Spring4Shell 和 XZ 后门。该列表会随着新的高知名度漏洞的披露而更新。

你可以配置哪些 CVE 被认为是高知名度的，并启用对 CISA 已知被利用漏洞目录的跟踪。

### 供应链证明

**供应链证明**策略类型检查你的镜像是否具有 [SBOM](/build/metadata/attestations/sbom) 和[出处](/build/metadata/attestations/slsa-provenance)证明。如果镜像缺少任一证明类型，则不合规。

要确保合规性，请在构建时使用证明：

```console
$ docker buildx build --provenance=true --sbom=true -t <IMAGE> --push .
```

### 默认非 root 用户

**默认非 root 用户**策略类型检测配置为以 `root` 用户运行的镜像。使用 [`USER`](/reference/dockerfile#user) Dockerfile 指令为运行时阶段设置非 root 默认用户。

### 已批准的基础镜像

**已批准的基础镜像**策略类型确保你使用的基础镜像与可配置的全局模式白名单匹配。如果基础镜像引用不匹配任何允许的模式，则镜像不合规。

你的镜像需要出处证明才能成功评估此策略。有关更多信息，请参阅[无基础镜像数据](#no-base-image-data)。

<!-- vale Docker.HeadingSentenceCase = YES -->

## 无基础镜像数据

**无过期基础镜像**和**已批准的基础镜像**策略需要出处证明来确定构建中使用的基础镜像。如果没有这些证明，这些策略会报告**无数据**。

要确保 Docker Scout 始终具有基础镜像信息，请在构建时附加出处证明：

```console
$ docker buildx build --provenance=true -t <IMAGE> --push .
```
