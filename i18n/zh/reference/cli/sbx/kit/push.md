---
title: sbx kit push
description: 将工具包制品推送到 OCI 注册表
---

# sbx kit push

**描述：** 将工具包制品推送到 OCI 注册表

**用法：** `sbx kit push DIRECTORY REFERENCE [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

打包包含 spec.yaml 的工具包目录并推送到 OCI 注册表。
使用 registry/repo:tag 引用。工具包的架构选择制品格式。

每次推送都会附加来源证明。使用 --sign 还可以签名清单和来源证明；除非提供 --key，否则签名是无密钥的。

对于 Docker Hub，sbx 登录会话优先。其他注册表使用通过 sbx secret set --registry 设置的密钥。两者都回退到 Docker 凭据。注册表必须支持 HTTPS。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--identity-token` |  | 用于无密钥签名的 OIDC 身份令牌；默认为环境 CI 提供者，然后是交互式浏览器登录 |
| `--identity-token-file` |  | 保存 OIDC 身份令牌的文件；使其不出现在进程参数中 |
| `--key` |  | 用于基于密钥签名的私钥（PEM）；省略以进行无密钥签名 |
| `--sign` |  | 签名推送的工具包并将签名作为 OCI 引用者附加 |
| `--tlog-upload` | `true` | 将无密钥签名上传到 Rekor 透明日志；对于私有工具包设置为 false |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx kit push ./my-kit ghcr.io/myorg/my-kit:1.0

# 签名推送的工具包（无密钥）
sbx kit push ./my-kit ghcr.io/myorg/my-kit:1.0 --sign
```
