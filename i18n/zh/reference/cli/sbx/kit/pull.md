---
title: sbx kit pull
description: 从 OCI 注册表拉取工具包制品
---

# sbx kit pull

**描述：** 从 OCI 注册表拉取工具包制品

**用法：** `sbx kit pull REFERENCE [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

从 OCI 注册表拉取工具包制品并将其负载保存到文件。
使用 registry/repo:tag 或 registry/repo@sha256:digest 引用。

输出扩展名遵循解析的制品格式：v1 为 .zip，v2 为 .tar.gz。使用 --output 选择文件路径。

对于 Docker Hub，sbx 登录会话优先。其他注册表使用通过 sbx secret set --registry 设置的密钥。两者都回退到 Docker 凭据。注册表必须支持 HTTPS。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-o`, `--output` |  | 输出文件路径（默认：从引用 + 格式派生） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx kit pull ghcr.io/myorg/my-kit:1.0

# 选择保存负载的位置
sbx kit pull ghcr.io/myorg/my-kit:1.0 --output my-kit.tar.gz
```
