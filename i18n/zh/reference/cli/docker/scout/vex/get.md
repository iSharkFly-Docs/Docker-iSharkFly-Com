---
title: docker scout vex get
description: 获取镜像的 VEX 证明
---

# docker scout vex get

**描述：** 获取镜像的 VEX 证明

**用法：** `docker scout vex get OPTIONS IMAGE`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能在版本之间发生变化而不发出警告，或者可能在未来版本中完全删除。

## 描述

docker scout vex get 命令获取镜像的 VEX 证明。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--key` | `https://registry.scout.docker.com/keyring/dhi/latest.pub` | 用于验证的签名密钥 |
| `--org` |  | Docker 组织的命名空间 |
| `-o`, `--output` |  | 将报告写入文件 |
| `--platform` |  | 要分析的镜像平台 |
| `--ref` |  | 如果提供的 tarball 包含多个引用，则使用的引用。<br>只能与 archive 一起使用 |
| `--skip-tlog` |  | 跳过针对公共事务日志的签名验证 |
| `--verify` |  | 验证证明上的签名 |
