---
title: 建议数据库源和匹配服务
description: 关于 Docker Scout 分析背后的建议数据库和 CVE 到软件包匹配服务的更多详细信息。
---

# 建议数据库源和匹配服务

可靠的信息源是 Docker Scout 能够提供相关且准确的软件工件评估的关键。
鉴于行业中来源和方法的多样性，漏洞评估结果的差异可能会发生并确实会发生。
本页描述了 Docker Scout 建议数据库及其 CVE 到软件包匹配方法如何处理这些差异。

## 建议数据库源

Docker Scout 从多个来源聚合漏洞数据。
数据持续更新，以确保您的安全态势实时使用最新可用信息表示。

Docker Scout 使用以下软件包仓库和安全跟踪器：

<!-- vale off -->

- [AlmaLinux Security Advisory](https://errata.almalinux.org/)
- [Alpine secdb](https://secdb.alpinelinux.org/)
- [Amazon Linux Security Center](https://alas.aws.amazon.com/)
- [Bitnami Vulnerability Database](https://github.com/bitnami/vulndb)
- [CISA Known Exploited Vulnerability Catalog](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [CISA Vulnrichment](https://github.com/cisagov/vulnrichment)
- [Chainguard Security Feed](https://packages.cgr.dev/chainguard/osv/all.json)
- [Debian Security Bug Tracker](https://security-tracker.debian.org/tracker/)
- [Exploit Prediction Scoring System (EPSS)](https://api.first.org/epss/)
- [GitHub Advisory Database](https://github.com/advisories/)
- [GitLab Advisory Database](https://gitlab.com/gitlab-org/advisories-community/)
- [Golang VulnDB](https://github.com/golang/vulndb)
- [National Vulnerability Database](https://nvd.nist.gov/)
- [Oracle Linux Security](https://linux.oracle.com/security/)
- [Photon OS 3.0 Security Advisories](https://github.com/vmware/photon/wiki/Security-Updates-3)
- [Python Packaging Advisory Database](https://github.com/pypa/advisory-database)
- [RedHat Security Data](https://www.redhat.com/security/data/metrics/)
- [Rocky Linux Security Advisory](https://errata.rockylinux.org/)
- [RustSec Advisory Database](https://github.com/rustsec/advisory-db)
- [SUSE Security CVRF](http://ftp.suse.com/pub/projects/security/cvrf/)
- [Ubuntu CVE Tracker](https://people.canonical.com/~ubuntu-security/cve/)
- [Wolfi Security Feed](https://packages.wolfi.dev/os/security.json)
- [inTheWild, a community-driven open database of vulnerability exploitation](https://github.com/gmatuz/inthewilddb)

<!-- vale on -->

当您为 Docker 组织启用 Docker Scout 时，
会在 Docker Scout 平台上配置一个新的数据库实例。
该数据库存储软件物料清单 (SBOM) 和有关您镜像的其他元数据。
当安全建议有关于漏洞的新信息时，
您的 SBOM 会与 CVE 信息交叉引用，以检测它如何影响您。

有关镜像分析如何工作的更多详细信息，请参阅[镜像分析页面](/scout/explore/analysis)。

## 严重性和评分优先级

Docker Scout 在确定 CVE 的严重性和评分时使用两个主要原则：

   - 来源优先级
   - CVSS 版本偏好

对于来源优先级，Docker Scout 遵循以下顺序：

  1. 供应商建议：Scout 始终使用与软件包和版本匹配的来源的严重性和评分数据。例如，Debian 软件包使用 Debian 数据。

  2. NIST 评分数据：如果供应商没有为 CVE 提供评分数据，Scout 会回退到 NIST 评分数据。

对于 CVSS 版本偏好，一旦 Scout 选择了来源，当两者都可用时，它更喜欢 CVSS v4 而不是 v3，因为 v4 是更现代和精确的评分模型。

## 漏洞匹配

传统工具通常依赖广泛的[通用产品枚举 (CPE)](https://en.wikipedia.org/wiki/Common_Platform_Enumeration) 匹配，
这可能导致许多误报结果。

Docker Scout 使用[软件包 URL (PURL)](https://github.com/package-url/purl-spec)
将软件包与 CVE 进行匹配，从而更精确地识别漏洞。
PURL 显著降低了误报的机会，仅关注真正受影响的软件包。

## 支持的软件包生态系统

Docker Scout 支持以下软件包生态系统：

- .NET
- GitHub packages
- Go
- Java
- JavaScript
- PHP
- Python
- RPM
- Ruby
- `alpm` (Arch Linux)
- `apk` (Alpine Linux)
- `deb` (Debian Linux 及其衍生版)
