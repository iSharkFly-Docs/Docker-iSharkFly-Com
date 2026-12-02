---
title: docker dhi attestation sbom
description: 显示 Docker Hardened Image 的 SPDX SBOM
---

# docker dhi attestation sbom

**描述：** 显示 Docker Hardened Image 的 SPDX SBOM

**用法：** `docker dhi attestation sbom <image>`

## 描述

以人类可读的格式显示附加到 Docker Hardened Image 的 SPDX SBOM 认证信息。

该命令从 OCI Referrers API 获取 SPDX SBOM 认证信息，
提取 SPDX 文档，并显示包含包表的摘要。

镜像可以指定为：
  - name:tag（例如，nginx:1.27）
  - namespace/name:tag（例如，dhi/nginx:1.27）
  - name@sha256:digest（例如，nginx@sha256:abc123...）

示例：
  # 显示镜像的 SBOM
  docker dhi attestation sbom dhi/nginx:1.27

  # 显示特定平台的 SBOM
  docker dhi attestation sbom dhi/nginx:1.27 --platform linux/amd64

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--platform` |  | 按平台过滤（例如，linux/amd64）。默认为 Docker daemon 平台 |
