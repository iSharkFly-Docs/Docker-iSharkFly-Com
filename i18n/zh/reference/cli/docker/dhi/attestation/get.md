---
title: docker dhi attestation get
description: 获取 Docker Hardened Image 的认证信息
---

# docker dhi attestation get

**描述：** 获取 Docker Hardened Image 的认证信息

**用法：** `docker dhi attestation get <image> <digest>`

## 描述

获取附加到 Docker Hardened Image 的认证信息。

返回从认证引用器中提取的 in-toto 声明。
必须提供引用器摘要以选择要检索的认证信息。
使用 'docker dhi attestation list' 来发现可用的认证摘要。

镜像可以指定为：
  - name:tag（例如，nginx:1.27）
  - namespace/name:tag（例如，dhi/nginx:1.27）
  - name@sha256:digest（例如，nginx@sha256:abc123...）

示例：
  # 通过引用器摘要获取认证信息
  docker dhi attestation get dhi/nginx:1.27 sha256:abc123...

  # 将认证信息保存到文件
  docker dhi attestation get dhi/nginx:1.27 sha256:abc123... -o provenance.json

  # 仅使用 jq 提取 predicate
  docker dhi attestation get dhi/nginx:1.27 sha256:abc123... | jq .predicate

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-o`, `--output` |  | 将输出写入文件而不是 stdout |
