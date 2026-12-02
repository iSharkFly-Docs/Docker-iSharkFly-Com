---
title: 搜索和评估 Docker 加固镜像
description: 了解如何使用 Docker Hub 目录、DHI CLI 和 Docker Scout 查找、比较和评估 Docker 加固镜像。
---

# 搜索和评估 Docker 加固镜像

## 搜索目录

您可以在 [Docker Hub 目录](https://hub.docker.com/hardened-images/catalog)中按类别浏览、搜索或过滤镜像。有关目录界面的详细信息,请参阅 [Docker Hub](/dhi/tools/hub)。

或者,使用 [DHI MCP 服务器](/dhi/tools/mcp)直接从您的 AI 助手搜索和检查目录,或使用 [DHI CLI](/dhi/tools/cli)从命令行浏览目录:

```console
$ docker dhi catalog list
```

按镜像类型、名称或合规要求过滤:

```console
$ docker dhi catalog list --type image
$ docker dhi catalog list --filter python
$ docker dhi catalog list --fips
$ docker dhi catalog list --stig
```

要查看仓库详细信息,包括可用标签和 CVE 计数:

```console
$ docker dhi catalog get python
```

## 比较和评估镜像

Docker Scout 允许您分析两个镜像之间的差异。将 DHI 与标准镜像进行比较可帮助您了解安全改进、包差异以及采用加固镜像的整体优势。

比较对以下情况很有用:

- 评估从标准镜像迁移到 DHI 时的安全改进
- 了解镜像变体之间的包和漏洞差异
- 评估自定义或更新的影响

### 先决条件

在比较镜像之前:

- 安装 [Docker Desktop](/desktop/) 以使用 Docker Scout 比较功能。
- 登录 `dhi.io` 以访问 Docker 加固镜像:

  ```console
  $ docker login dhi.io
  ```

### 基本比较

要将 Docker 加固镜像与另一个镜像进行比较,请使用 [`docker scout compare`](/reference/cli/docker/scout/compare) 命令:

```console
$ docker scout compare dhi.io/<image>:<tag> \
    --to <comparison-image>:<tag> \
    --platform <platform>
```

例如,要将 DHI Node.js 镜像与官方 Node.js 镜像进行比较:

```console
$ docker scout compare dhi.io/node:22-debian13 \
    --to node:22 \
    --platform linux/amd64
```

输出在顶部显示概览,包含关键比较指标,然后是详细的包和漏洞信息。示例概览:

```console
  ## Overview

                      │                    Analyzed Image                     │              Comparison Image
  ────────────────────┼───────────────────────────────────────────────────────┼─────────────────────────────────────────────
    Target            │  dhi.io/node:22-debian13                              │  node:22
      digest          │  55d471f61608                                         │  9ee3220f602f
      platform        │ linux/amd64                                           │ linux/amd64
      vulnerabilities │    0C     0H     0M     0L                            │    0C     1H     3M   153L     4?
                      │           -1     -3   -153     -4                     │
      size            │ 41 MB (-367 MB)                                       │ 408 MB
      packages        │ 19 (-726)                                             │ 745
```

### 过滤未更改的包

要仅关注差异并忽略未更改的包,请使用 `--ignore-unchanged` 标志:

```console
$ docker scout compare dhi.io/node:22-debian13 \
    --to node:22 \
    --platform linux/amd64 \
    --ignore-unchanged
```

此输出仅突出显示两个镜像之间不同的包和漏洞。
