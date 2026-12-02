---
title: docker scout attestation add
description: 向镜像添加证明
---

# docker scout attestation add

**描述：** 向镜像添加证明

**用法：** `docker scout attestation add OPTIONS IMAGE [IMAGE...]`

**别名：** `docker scout attest add`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能用于测试和反馈，其功能或设计可能在版本之间发生变化而不发出警告，或在未来版本中完全删除。

## 描述

docker scout attestation add 命令向镜像添加证明。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--file` |  | 要附加的证明的文件位置 |
| `--org` |  | Docker 组织的命名空间 |
| `--predicate-type` |  | 证明的谓词类型 |
| `--referrer` |  | 使用 OCI referrer API 推送证明 |
| `--referrer-repository` | `registry.scout.docker.com` | 推送 referrer 的仓库 |
