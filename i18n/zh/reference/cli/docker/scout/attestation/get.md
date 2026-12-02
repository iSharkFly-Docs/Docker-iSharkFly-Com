---
title: docker scout attestation get
description: 获取镜像的证明
---

# docker scout attestation get

**描述：** 获取镜像的证明

**用法：** `docker scout attestation get OPTIONS IMAGE [DIGEST]`

**别名：** `docker scout attest get`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能用于测试和反馈，其功能或设计可能在版本之间发生变化而不发出警告，或在未来版本中完全删除。

## 描述

docker scout attestation get 命令获取镜像的证明。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--key` | `https://registry.scout.docker.com/keyring/dhi/latest.pub` | 用于验证的签名密钥 |
| `--org` |  | Docker 组织的命名空间 |
| `-o`, `--output` |  | 将报告写入文件 |
| `--platform` |  | 要分析的镜像平台 |
| `--predicate` |  | 仅获取 in-toto 谓词，删除主题 |
| `--predicate-type` |  | 证明的谓词类型 |
| `--ref` |  | 如果提供的 tarball 包含多个引用，则使用的引用。<br>只能与 archive 一起使用 |
| `--skip-tlog` |  | 跳过针对公共事务日志的签名验证 |
| `--verify` |  | 验证证明上的签名 |
