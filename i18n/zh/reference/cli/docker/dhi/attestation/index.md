---
title: docker dhi attestation
description: 查看 Docker Hardened Images 的认证信息
---

# docker dhi attestation

**描述：** 查看 Docker Hardened Images 的认证信息

**别名：** `docker dhi attest`, `docker dhi a`

## 描述

用于列出和检查附加到 Docker Hardened Images 的认证信息的命令


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--org` |  | Docker Hub 组织（覆盖配置） |

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker dhi attestation get`](/reference/cli/docker/dhi/attestation/get) | 获取 Docker Hardened Image 的认证信息 |
| [`docker dhi attestation list`](/reference/cli/docker/dhi/attestation/list) | 列出 Docker Hardened Image 的认证信息 |
| [`docker dhi attestation sbom`](/reference/cli/docker/dhi/attestation/sbom) | 显示 Docker Hardened Image 的 SPDX SBOM |
