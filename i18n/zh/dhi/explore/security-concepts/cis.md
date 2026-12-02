---
title: CIS 基准
description: 了解 Docker Hardened Images 如何符合 CIS Docker 基准，帮助组织加固容器镜像以实现安全部署。
---

# CIS 基准

## 什么是 CIS Docker 基准？

[CIS Docker 基准](https://www.cisecurity.org/benchmark/docker)是全球公认的 CIS 基准的一部分，由[互联网安全中心 (CIS)](https://www.cisecurity.org/) 开发。它为 Docker 容器生态系统的所有方面定义了推荐的安全配置，包括容器主机、Docker 守护进程、容器镜像和容器运行时。

## 为什么 CIS 基准合规性很重要

遵循 CIS Docker 基准可帮助组织：

- 通过广泛认可的加固指南降低安全风险。
- 满足引用 CIS 控制的监管或合同要求。
- 跨团队标准化镜像和 Dockerfile 实践。
- 通过基于公共标准的配置决策展示审计准备情况。

## Docker Hardened Images 如何符合 CIS 基准

Docker Hardened Images (DHIs) 在设计时考虑了安全性，并经过验证符合 CIS Docker 基准中适用于容器镜像和 Dockerfile 配置范围的相关控制。

符合 CIS 的 DHI 符合第 4 节中的所有控制，唯一的例外是要求 Docker Content Trust (DCT) 的控制，而 [Docker 已正式弃用该功能](https://www.docker.com/blog/retiring-docker-content-trust/)。相反，DHI 使用 Cosign 进行[签名](/dhi/explore/security-concepts/signatures)，提供更高级别的真实性和完整性。通过从符合 CIS 的 DHI 开始，团队可以更快速、更自信地采用基准中的镜像级最佳实践。

> [!NOTE]
>
> CIS Docker 基准还包括主机、守护进程和运行时的控制。符合 CIS 的 DHI 仅涉及镜像和 Dockerfile 范围（第 4 节）。整体合规性仍然取决于你如何配置和操作更广泛的环境。

## 识别符合 CIS 的镜像

符合 CIS 的镜像在 Docker Hardened Images 目录中标记为 **CIS**。要找到它们，请[搜索目录](/dhi/how-to/search-evaluate)并在各个列表中查找 **CIS** 标识。

## 获取基准

直接从 CIS 下载最新的 CIS Docker 基准：
https://www.cisecurity.org/benchmark/docker
