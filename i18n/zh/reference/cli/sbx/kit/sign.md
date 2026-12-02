---
title: sbx kit sign
description: 签名工具包制品
---

# sbx kit sign

**描述：** 签名工具包制品

**用法：** `sbx kit sign REFERENCE [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

使用与 cosign 兼容的 Sigstore 签名对工具包制品进行签名。

对于本地目录，分离的签名包会写入 spec.yaml 旁边的 kit.sig.bundle。对于 OCI 引用，签名作为 OCI 引用者附加到工具包清单。

默认情况下签名是无密钥的（Fulcio + Rekor），这需要 OIDC 身份令牌。在 CI 中，令牌由检测到的平台自动生成（GitHub Actions、Buildkite、GCP、SPIFFE 或磁盘上的投影服务账户令牌）。在其他地方，使用 --identity-token-file 或 --identity-token 提供，或完成交互式浏览器登录。优先使用文件形式：进程参数可被其他本地用户读取，并记录在 shell 历史中。令牌永远不会从 SIGSTORE_ID_TOKEN 读取，因此无法由任何可以设置环境变量的东西选择。使用 --key 进行基于密钥的签名，使用未加密的 PEM 私钥。

对于签名事件不能泄漏到公共日志的私有工具包，传递 --tlog-upload=false 跳过 Rekor 透明日志。这仅影响无密钥签名（基于密钥的签名从不上传到 Rekor），并要求签名配置提供时间戳机构，以便签名在短期证书过期后仍可验证。对于完全离线的私有签名，优先使用带 --key 的基于密钥签名。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--identity-token` |  | 用于无密钥签名的 OIDC 身份令牌；默认为环境 CI 提供者，然后是交互式浏览器登录 |
| `--identity-token-file` |  | 保存 OIDC 身份令牌的文件；使其不出现在进程参数中 |
| `--key` |  | 用于基于密钥签名的私钥（PEM）；省略以进行无密钥签名 |
| `--tlog-upload` | `true` | 将无密钥签名上传到 Rekor 透明日志；对于私有工具包设置为 false |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 无密钥签名本地工具包目录
sbx kit sign ./my-kit/

# 基于密钥签名 OCI 工具包
sbx kit sign --key cosign.key ghcr.io/org/my-kit:1.0

# 无密钥签名但不上传到公共透明日志
sbx kit sign --tlog-upload=false ghcr.io/org/private-kit:1.0
```
