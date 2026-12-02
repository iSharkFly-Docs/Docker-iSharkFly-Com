---
title: 资源和反馈
description: Docker 加固镜像的其他资源、社区链接、GitHub 存储库以及如何提供反馈。
---

# 资源和反馈

本页面提供了指向 Docker 加固镜像（DHI）的其他资源、社区频道和反馈方式的链接。

有关产品信息和功能比较，请访问 [Docker 加固镜像产品页面](https://www.docker.com/products/hardened-images/)。

## 指南

有关保护容器镜像的教程，请遵循[保护您的软件供应链](https://docs.docker.com/learn/paths/secure-your-software-supply-chain/)学习路径。

## Docker Hub

Docker 加固镜像可在 Docker Hub 上获取：

- [Docker 加固镜像目录](https://dhi.io)：从官方目录浏览和拉取 Docker 加固镜像
- [Docker Hub MCP 服务器](https://hub.docker.com/mcp/server/dockerhub/overview)：MCP 服务器，用于列出您组织中可用的 Docker 加固镜像（DHI）

## GitHub 存储库和资源

Docker 加固镜像存储库可在 [docker-hardened-images](https://github.com/docker-hardened-images) GitHub 组织中获取：

- [目录](https://github.com/docker-hardened-images/catalog)：DHI 定义文件和目录元数据
- [公告](https://github.com/docker-hardened-images/advisories)：与 DHI 一起分发的 OSS 软件包的 CVE 公告
  - [扫描器供应商集成指南](https://github.com/docker-hardened-images/advisories/tree/main/integration)：扫描器供应商集成 DHI VEX 支持的参考
- [密钥环](https://github.com/docker-hardened-images/keyring)：公共签名密钥和验证工具
- [日志](https://github.com/docker-hardened-images/log)：Docker 加固镜像的引用日志（标签 > 摘要）
- [策略](https://github.com/docker-hardened-images/policies)：用于强制执行 DHI 安全和合规标准的 Docker Scout 策略的 Rego 源代码
- [dhictl](https://github.com/docker-hardened-images/dhictl)：用于管理和与 Docker 加固镜像交互的命令行界面
- [Terraform Provider](https://github.com/docker-hardened-images/terraform-provider-dhi)：用于管理 DHI 资源的 Terraform provider（[Terraform Registry](https://registry.terraform.io/providers/docker-hardened-images/dhi/latest/docs)）

## 其他资源

- [开始免费试用](https://hub.docker.com/hardened-images/start-free-trial)：探索 DHI 精选版和企业版功能，包括 FIPS/STIG 变体、自定义和 SLA 支持的支持
- [支持服务级别协议](https://docs.docker.com/go/dhi-sla/)：查看 DHI 精选版和企业版订阅的 SLA 承诺
- [申请演示](https://www.docker.com/products/hardened-images/#getstarted)：获取有关 DHI 精选版和企业版订阅的个性化演示和信息
- [申请镜像](https://github.com/docker-hardened-images/catalog/issues)：提交特定 Docker 加固镜像的申请
- [Debian 软件包索引](https://dhi.io/deb/debian/main/index.html)：浏览 Docker 公共存储库中的加固 Debian 软件包
- [Alpine 软件包索引](https://dhi.io/apk/alpine/v3.24/main/index.html)：浏览 Docker 公共存储库中的加固 Alpine 软件包
- <a href="https://www.docker.com/pricing/contact-sales/" id="dkr_docs_cs_dhi_resources" class="link" rel="noopener">联系销售</a>：联系 Docker 销售团队进行企业咨询
- [Docker 支持](https://www.docker.com/support/)：访问 DHI 精选版和企业版客户的支持资源

## 反馈和社区

使用 [GitHub Discussions 讨论板](https://github.com/orgs/docker-hardened-images/discussions)与 DHI 团队互动，以获取一般问题、最佳实践、安全提示和社区公告。

要报告错误、请求功能或建议文档改进，请在目录存储库中[开启一个 issue](https://github.com/docker-hardened-images/catalog/issues)。

## 安全披露

在协调披露和解决之前，请勿发布漏洞的详细信息。如果您发现安全漏洞，请按照 Docker 的[安全披露政策](https://www.docker.com/trust/vulnerability-disclosure-policy/)负责任地报告。
