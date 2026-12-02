---
title: 使用策略验证构建输入
description: 通过使用构建策略验证镜像、Git 仓库和依赖项来保护您的 Docker 构建
---

# 使用策略验证构建输入

使用 Docker 构建通常涉及下载远程资源。这些外部依赖项,例如 Docker 镜像、Git 仓库、远程文件和其他工件,被称为构建输入。

例如:

- 从镜像仓库拉取镜像
- 克隆源代码仓库
- 通过 HTTPS 从服务器获取文件

在使用构建输入时,验证内容是否符合您的预期是个好主意。一种方法是对 `ADD` Dockerfile 指令使用 `--checksum` 选项。这让您可以在将远程资源拉入构建时验证其 SHA256 校验和:

```dockerfile
ADD --checksum=sha256:c0ff3312345… https://example.com/archive.tar.gz /
```

如果远程 `archive.tar.gz` 文件与 Dockerfile 预期的校验和不匹配,构建将失败。

校验和可以验证内容是否与您的预期匹配,但仅适用于 `ADD` 指令。它们不会告诉您内容来自何处或如何生成。您无法使用校验和来强制执行诸如"镜像必须签名"或"依赖项必须来自已批准的源"之类的约束。

构建策略解决了这个问题。它们允许您定义验证所有构建输入的规则,在整个构建过程中强制执行来源证明、已批准的镜像仓库和已签名的 Git 标签等要求。

## 先决条件

构建策略目前是一个实验性功能。要尝试它,您需要:

- Buildx 0.31.0 或更高版本 - 检查您的版本: `docker buildx version`
- BuildKit 0.27.0 或更高版本 - 验证: `docker buildx inspect --bootstrap`

如果您使用的是 Docker Desktop,请确保您使用的版本包含这些更新。

## 构建策略

Buildx 版本 0.31.0 添加了对构建策略的支持。构建策略是保护 Docker 构建供应链的规则,有助于防止上游受损、恶意依赖项和对构建输入的未经授权修改。

构建策略允许您对用于构建项目的输入强制执行扩展验证,例如:

- Docker 镜像必须使用摘要引用（不能仅使用标签）
- 镜像必须具有来源证明和 cosign 签名
- Git 标签由维护者使用 PGP 公钥签名
- 所有远程工件必须使用 HTTPS 并包含用于验证的校验和

构建策略使用声明性策略语言 Rego 定义,该语言是为 [Open Policy Agent (OPA)](https://www.openpolicyagent.org/) 创建的。以下示例显示了用 Rego 编写的最小构建策略。

```rego [Dockerfile.rego]
package docker

default allow := false

# 允许此构建的任何本地输入
# 例如: 本地构建上下文,或本地 Dockerfile
allow if input.local

# 允许镜像,但仅当它们具有来源证明时
allow if {
    input.image.hasProvenance
}

decision := {"allow": allow}
```

如果与此策略关联的 Dockerfile 在 `FROM` 指令中引用了没有来源证明的镜像,则会违反策略,构建将失败。

## 策略如何工作

当您运行 `docker buildx build` 时,Buildx:

1. 解析所有构建输入（镜像、Git 仓库、HTTP 下载）
2. 查找与您的 Dockerfile 名称匹配的策略文件（例如 `Dockerfile.rego`）
3. 在构建开始之前针对策略评估每个输入
4. 仅当所有输入都通过策略时才允许构建继续

策略使用 Rego（Open Policy Agent 的策略语言）编写。您不需要成为 Rego 专家 - [介绍](/build/policies/intro)教程会教您所需的一切。

策略文件与您的 Dockerfile 放在一起:

```text
project/
├── Dockerfile
├── Dockerfile.rego
└── src/
```

不需要额外的配置 - Buildx 会在您构建时自动查找并加载策略。

## 用例

构建策略帮助您对 Docker 构建强制执行安全性和合规性要求。策略提供价值的常见场景:

### 强制执行基础镜像标准

要求所有生产 Dockerfile 使用带有摘要引用的特定已批准基础镜像。防止开发人员使用未经安全团队审查的任意镜像。

### 验证第三方依赖项

当您的构建从互联网下载文件、库或工具时,验证它们来自可信源并匹配预期的校验和或签名。这可以防止供应链攻击,其中上游依赖项被破坏。

### 确保签名发布

要求所有依赖项具有来自可信方的有效签名。

- 检查您在构建中克隆的 Git 仓库的 GPG 签名
- 使用 Sigstore 验证来源证明签名

### 满足合规要求

某些监管框架要求提供证据证明您验证了构建输入。构建策略为您提供了一种可审计的声明性方式来证明您正在根据安全标准检查依赖项。

### 分离开发和生产规则

对生产构建应用更严格的验证,同时在开发期间允许更多灵活性。同一个策略文件可以包含基于构建上下文或目标的条件规则。

## 入门

准备开始编写策略了吗? [介绍](/build/policies/intro)教程将引导您创建第一个策略并教授您需要的 Rego 基础知识。

有关实际使用指南,请参阅[使用构建策略](/build/policies/usage)。

有关您可以复制和调整的实际示例,请参阅[示例策略](/build/policies/examples)库。
