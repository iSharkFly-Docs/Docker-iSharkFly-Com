---
title: 探索 Docker 加固镜像
description: 了解 Docker 加固镜像及其用途、构建和测试方式，以及安全性的共同责任模型。
---

# 探索 Docker 加固镜像

Docker 加固镜像（DHI）是由 Docker 维护的最小化、安全且生产就绪的容器基础镜像和应用程序镜像。旨在减少漏洞并简化合规性，DHI 可以轻松集成到您现有的基于 Docker 的工作流中，几乎不需要重新配置工具。

本节帮助您了解什么是 Docker 加固镜像、它们如何构建和测试、可用的不同类型，以及 Docker 和您作为用户之间如何共同承担责任。

## 了解更多关于 Docker 加固镜像的信息

- [什么是加固镜像以及为什么使用它们？](/dhi/explore/what): 了解什么是加固镜像、Docker 加固镜像如何构建、它们与典型基础镜像和应用程序镜像的区别，以及为什么应该使用它们。
- [构建流程](/dhi/explore/build-process): 了解 Docker 如何通过自动化、以安全为重点的流水线构建、测试和维护 Docker 加固镜像。
- [镜像类型](/dhi/explore/available): 了解 Docker 加固镜像目录中提供的不同镜像类型、发行版和变体。
- [扫描器集成](/dhi/explore/scanner-integrations): 了解哪些漏洞扫描器与 Docker 加固镜像集成并支持 OpenVEX 等开放标准。
- [镜像测试](/dhi/explore/test): 查看 Docker 加固镜像如何自动测试标准合规性、功能和安全性。
- [恶意软件扫描](/dhi/explore/malware-scanning): 了解 Docker 如何扫描 Docker 加固镜像中的病毒和恶意软件，以及如何查看和验证扫描证明。
- [责任概述](/dhi/explore/responsibility): 了解在使用 Docker 加固镜像作为安全软件供应链的一部分时，Docker 的角色和您的责任。
- [欧盟数据驻留](/dhi/explore/eu-region): 了解当您的订阅位于欧盟地区时，Docker 如何在欧盟存储您的镜像副本和定制镜像。
- [安全概念](/dhi/explore/security-concepts/): 了解 Docker 加固镜像背后的核心概念——签名证明、不可变摘要、SLSA、VEX 等。
