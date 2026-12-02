---
title: Docker Hardened Images 中的 glibc 和 musl 支持
description: 比较 DHI 的 glibc 和 musl 变体，为你的应用程序的兼容性、大小和性能需求选择正确的基础镜像。
---

# Docker Hardened Images 中的 glibc 和 musl 支持

Docker Hardened Images (DHI) 旨在优先考虑安全性，而不牺牲与更广泛的开源和企业软件生态系统的兼容性。这种兼容性的一个关键方面是对常见 Linux 标准库的支持：`glibc` 和 `musl`。

## 什么是 glibc 和 musl？

当你运行基于 Linux 的容器时，镜像的 C 库在应用程序与操作系统交互的方式中起着关键作用。大多数现代 Linux 发行版依赖于以下标准 C 库之一：

- `glibc`（GNU C 库）：主流发行版（如 Debian、Ubuntu 和 Red Hat Enterprise Linux）上的标准 C 库。它得到广泛支持，通常被认为是跨语言、框架和企业软件最兼容的选项。

- `musl`：`glibc` 的轻量级替代方案，通常用于最小化发行版，如 Alpine Linux。虽然它提供更小的镜像大小和性能优势，但 `musl` 并不总是与期望 `glibc` 的软件完全兼容。

## DHI 兼容性

DHI 镜像提供基于 `glibc`（例如，Debian）和基于 `musl`（例如，Alpine）的变体。对于兼容性至关重要的企业应用程序和语言运行时，我们建议使用基于 glibc 的 DHI 镜像。

## 选择 glibc 还是 musl？

Docker Hardened Images 提供基于 glibc（Debian）和基于 musl（Alpine）的变体，允许你为你的工作负载选择最佳选项。

选择基于 Debian（`glibc`）的镜像，如果：

- 你需要与企业工作负载、语言运行时或专有软件的广泛兼容性。
- 你正在使用依赖于 `glibc` 的 .NET、Java 或 Python 等生态系统与原生扩展。
- 你希望最小化由于库不兼容而导致运行时错误的风险。

选择基于 Alpine（`musl`）的镜像，如果：

- 你想要具有更小镜像大小和减少的表面区域的最小占用空间。
- 你正在构建一个自定义或严格控制的应用程序堆栈，其中依赖项是已知且经过测试的。
- 你优先考虑启动速度和精简部署，而不是最大兼容性。

如果你不确定，请从基于 Debian 的镜像开始以确保兼容性，并在你对应用程序的依赖项有信心后评估 Alpine。
