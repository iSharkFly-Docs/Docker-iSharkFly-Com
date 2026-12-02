---
title: docker trust
description: 管理 Docker 镜像的信任
---

# docker trust

**描述：** 管理 Docker 镜像的信任

**用法：** `docker trust`

## 描述

管理 Docker 镜像的信任

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker trust inspect`](/reference/cli/docker/trust/inspect) | 返回关于密钥和签名的低级信息 |
| [`docker trust key`](/reference/cli/docker/trust/key/) | 管理用于签名 Docker 镜像的密钥 |
| [`docker trust revoke`](/reference/cli/docker/trust/revoke) | 删除镜像的信任 |
| [`docker trust sign`](/reference/cli/docker/trust/sign) | 签名镜像 |
| [`docker trust signer`](/reference/cli/docker/trust/signer/) | 管理可以签名 Docker 镜像的实体 |
