---
title: docker model context create
description: 创建一个命名的模型运行器上下文
---

# docker model context create

**描述：** 创建一个命名的模型运行器上下文

**用法：** `docker model context create NAME`

## 描述

创建一个命名的模型运行器上下文

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--description` |  | 此上下文的可选人类可读描述 |
| `--host` |  | 模型运行器 API 基础 URL（例如 http://192.168.1.100:12434） |
| `--tls` |  | 为到此上下文的连接启用 TLS |
| `--tls-ca-cert` |  | 用于 TLS 验证的自定义 CA 证书 PEM 文件的路径 |
| `--tls-skip-verify` |  | 跳过 TLS 服务器证书验证 |
