---
title: docker dhi attestation list
description: 列出 Docker Hardened Image 的认证信息
---

# docker dhi attestation list

**描述：** 列出 Docker Hardened Image 的认证信息

**用法：** `docker dhi attestation list <image>`

## 描述

列出附加到 Docker Hardened Image 的所有认证信息。

镜像可以指定为：
  - name:tag（例如，nginx:1.27）
  - namespace/name:tag（例如，dhi/nginx:1.27）
  - name@sha256:digest（例如，nginx@sha256:abc123...）

当提供标签时，摘要将从容器注册表中解析。
使用 --platform 在镜像为多平台索引时选择特定的平台清单。

认证信息通过 OCI Referrers API 从 Docker Scout 引用器注册表中检索。

示例：
  # 通过标签列出镜像的认证信息
  docker dhi attestation list dhi/nginx:1.27

  # 列出特定平台的认证信息
  docker dhi attestation list dhi/nginx:1.27 --platform linux/amd64

  # 通过摘要列出镜像的认证信息
  docker dhi attestation list dhi/nginx@sha256:abc123...

  # 按 predicate 类型过滤
  docker dhi attestation list dhi/nginx:1.27 --predicate-type https://spdx.dev/Document

  # 按多个 predicate 类型过滤
  docker dhi attestation list dhi/nginx:1.27 --predicate-type https://spdx.dev/Document --predicate-type https://slsa.dev/provenance/v1

  # 以 JSON 格式输出
  docker dhi attestation list dhi/nginx:1.27 --json

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--json` |  | 以 JSON 格式输出 |
| `--platform` |  | 按平台过滤（例如，linux/amd64）。默认为 Docker daemon 平台 |
| `--predicate-type` |  | 按 predicate 类型过滤（可以多次指定） |
