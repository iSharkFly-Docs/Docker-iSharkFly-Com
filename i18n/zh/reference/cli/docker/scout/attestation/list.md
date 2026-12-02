---
title: docker scout attestation list
description: 列出镜像的证明
---

# docker scout attestation list

**描述：** 列出镜像的证明

**用法：** `docker scout attestation list OPTIONS IMAGE`

**别名：** `docker scout attest list`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能用于测试和反馈，其功能或设计可能在版本之间发生变化而不发出警告，或在未来版本中完全删除。

## 描述

docker scout attestation list 命令列出镜像的证明。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` | `list` | 输出格式：<br>- list：镜像的证明列表<br>- json：证明列表的 json 表示（默认为 "json"） |
| `--org` |  | Docker 组织的命名空间 |
| `-o`, `--output` |  | 将报告写入文件 |
| `--platform` |  | 要分析的镜像平台 |
| `--predicate-type` |  | 证明的谓词类型 |
| `--ref` |  | 如果提供的 tarball 包含多个引用，则使用的引用。<br>只能与 archive 一起使用 |
