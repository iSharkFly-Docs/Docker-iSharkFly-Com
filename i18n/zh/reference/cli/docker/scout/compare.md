---
title: docker scout compare
description: 比较两个镜像并显示差异（实验性）
---

# docker scout compare

**描述：** 比较两个镜像并显示差异（实验性）

**用法：** `docker scout compare --to IMAGE|DIRECTORY|ARCHIVE [IMAGE|DIRECTORY|ARCHIVE]`

**别名：** `docker scout diff`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能用于测试和反馈，其功能或设计可能在版本之间发生变化而不发出警告，或在未来版本中完全删除。

## 描述

`docker scout compare` 命令分析两个镜像并显示比较结果。

> 此命令是**实验性的**，其行为可能在未来发生变化

此命令的预期用途是比较同一镜像的两个版本。
例如，当构建新镜像并与生产环境中运行的版本进行比较时。

如果未指定镜像，则使用最近构建的镜像作为比较目标。

支持以下工件类型：

- 镜像
- OCI 布局目录
- Tarball 归档，由 `docker save` 创建
- 本地目录或文件

默认情况下，该工具期望镜像引用，例如：

- `redis`
- `curlimages/curl:7.87.0`
- `mcr.microsoft.com/dotnet/runtime:7.0`

如果要分析的工件是 OCI 目录、tarball 归档、本地文件或目录，
或者如果要控制镜像的解析来源，则必须在引用前加上以下前缀之一：

- `image://`（默认）使用本地镜像，或回退到注册表查找
- `local://` 使用本地镜像存储中的镜像（不进行注册表查找）
- `registry://` 使用注册表中的镜像（不使用本地镜像）
- `oci-dir://` 使用 OCI 布局目录
- `archive://` 使用 tarball 归档，由 `docker save` 创建
- `fs://` 使用本地目录或文件
- `sbom://` SPDX 文件或带有 SPDX 谓词的 in-toto 证明文件或 `syft` json SBOM 文件

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-x`, `--exit-on` |  | 逗号分隔的条件列表，如果情况变差或发生变化，则使操作步骤失败，选项包括：vulnerability、policy、package |
| `--format` | `text` | 生成的漏洞报告的输出格式：<br>- text：默认输出，根据终端使用纯文本（有或无颜色）<br>- markdown：Markdown 输出<br>- json：JSON 输出 |
| `--hide-policies` |  | 从输出中隐藏策略状态 |
| `--ignore-base` |  | 过滤掉基础镜像引入的 CVE |
| `--ignore-suppressed` |  | 根据指定的例外范围过滤 Scout 例外中发现的 CVE |
| `--ignore-unchanged` |  | 过滤掉未更改的包 |
| `--multi-stage` |  | 显示来自多阶段 Docker 构建的包 |
| `--only-fixed` |  | 仅显示可修复的 CVE |
| `--only-package-type` |  | 逗号分隔的包类型列表（如 apk、deb、rpm、npm、pypi、golang 等） |
| `--only-policy` |  | 逗号分隔的要评估的策略列表 |
| `--only-severity` |  | 逗号分隔的严重性列表（critical、high、medium、low、unspecified），用于按严重性过滤 CVE |
| `--only-stage` |  | 逗号分隔的多阶段 Docker 构建阶段名称列表 |
| `--only-unfixed` |  | 仅显示未修复的 CVE |
| `--only-vex-affected` |  | 通过状态不受影响的 VEX 声明过滤 CVE |
| `--org` |  | Docker 组织的命名空间 |
| `-o`, `--output` |  | 将报告写入文件 |
| `--platform` |  | 要分析的镜像平台 |
| `--policy-bundle` |  | 要评估的策略包的 OCI 引用（可重复） |
| `--policy-config` |  | 配置策略启用和输入的 JSON 文件的路径或 http(s) URL |
| `--policy-dir` |  | 本地 .rego 策略文件目录的路径（可重复） |
| `--policy-file` |  | .rego 策略文件的路径或 http(s) URL（可重复） |
| `--ref` |  | 如果提供的 tarball 包含多个引用，则使用的引用。<br>只能与 archive 一起使用 |
| `--to` |  | 要比较的镜像、目录或归档 |
| `--to-env` |  | 要比较的环境名称 |
| `--to-latest` |  | 要比较的最新处理镜像 |
| `--to-ref` |  | 如果提供的 tarball 包含多个引用，则使用的引用。<br>只能与 archive 一起使用。 |
| `--vex-author` | `[<.*@docker.com>]` | 要接受的 VEX 声明作者列表 |
| `--vex-location` |  | 包含 VEX 声明的目录或文件的文件位置 |

## 示例

### 将最近构建的镜像与最新标签进行比较

```console
$ docker scout compare --to namespace/repo:latest
```

### 将本地构建与注册表中的相同标签进行比较

```console
$ docker scout compare local://namespace/repo:latest --to registry://namespace/repo:latest
```

### 忽略基础镜像

```console
$ docker scout compare --ignore-base --to namespace/repo:latest namespace/repo:v1.2.3-pre
```

### 生成 markdown 输出

```console
$ docker scout compare --format markdown --to namespace/repo:latest namespace/repo:v1.2.3-pre
```

### 仅比较 maven 包并仅显示 maven 包的严重漏洞

```console
$ docker scout compare --only-package-type maven --only-severity critical --to namespace/repo:latest namespace/repo:v1.2.3-pre
```

### 显示两个镜像的所有策略结果

```console
docker scout compare --to namespace/repo:latest namespace/repo:v1.2.3-pre
```
