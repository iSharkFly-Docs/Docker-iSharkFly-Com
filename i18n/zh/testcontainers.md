---
title: Testcontainers
description: 了解如何使用 Testcontainers 在您喜欢的编程语言中以编程方式运行容器。
---

# Testcontainers

Testcontainers 是一组开源库，提供简单轻量级的 API，用于引导本地开发和测试依赖项，这些依赖项通过 Docker 容器包装真实服务。使用 Testcontainers，您可以编写依赖于与生产环境中相同服务的测试，而无需使用模拟或内存服务。

- [什么是 Testcontainers？](https://testcontainers.com/getting-started/#what-is-testcontainers): 了解 Testcontainers 的功能及其主要优势
- [Testcontainers 工作流](https://testcontainers.com/getting-started/#testcontainers-workflow): 理解 Testcontainers 工作流

## 快速入门

### 支持的语言

Testcontainers 支持最流行的编程语言，Docker 赞助以下 Testcontainers 实现的开发：

- [Go](https://golang.testcontainers.org/quickstart/)
- [Java](https://java.testcontainers.org/quickstart/junit_5_quickstart/)

其余的由社区驱动，由独立贡献者维护。

### 前置条件

Testcontainers 需要兼容 Docker API 的容器运行时。在开发过程中，Testcontainers 会针对 Linux 上的 Docker 最新版本以及 Mac 和 Windows 上的 Docker Desktop 进行积极测试。这些 Docker 环境会被 Testcontainers 自动检测和使用，无需任何额外配置。

可以配置 Testcontainers 以适用于其他 Docker 设置，例如远程 Docker 主机或 Docker 替代方案。但是，这些设置在主要开发工作流中没有得到积极测试，因此并非所有 Testcontainers 功能都可用，可能需要额外的手动配置。

如果您对设置的配置详细信息或是否支持运行基于 Testcontainers 的测试有更多问题，请通过 [Slack](https://slack.testcontainers.org/) 联系 Testcontainers 团队和 Testcontainers 社区的其他用户。

- [Testcontainers for Go](https://golang.testcontainers.org/quickstart/): 一个 Go 包，使创建和清理用于自动化集成/冒烟测试的基于容器的依赖项变得简单。
- [Testcontainers for Java](https://java.testcontainers.org/): 一个支持 JUnit 测试的 Java 库，提供轻量级、一次性的可在 Docker 容器中运行的任何内容的实例。
