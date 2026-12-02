---
title: sbx kit provenance
description: 显示附加到工具包的 SLSA 来源证明
---

# sbx kit provenance

**描述：** 显示附加到工具包的 SLSA 来源证明

**用法：** `sbx kit provenance REFERENCE [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

打印附加到 OCI 工具包的 SLSA 来源证明。

来源证明由 `sbx kit push` 作为工具包清单的 OCI 引用者附加。它记录工具包的内容摘要、其规范声明的沙箱镜像，以及推送工具包的源 git 提交。

未使用 --sign 推送的来源证明是未签名的：它会被打印但标记为 UNSIGNED，因为任何具有仓库推送访问权限的人都可能编写它。要验证签名的证明，请为基于密钥的签名传递 --key，或为无密钥签名传递 --certificate-identity（或 --certificate-identity-regexp）以及 --certificate-oidc-issuer（或其正则表达式形式）；只有验证通过且其主题与工具包自身摘要匹配的证明才会报告为 VERIFIED。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--certificate-identity` |  | 精确的无密钥签名者身份（证书 SAN） |
| `--certificate-identity-regexp` |  | 无密钥签名者身份正则表达式（证书 SAN） |
| `--certificate-oidc-issuer` |  | 精确的无密钥 OIDC 颁发者 |
| `--certificate-oidc-issuer-regexp` |  | 无密钥 OIDC 颁发者正则表达式 |
| `--format` |  | 输出格式：table、json 或 yaml |
| `--insecure-ignore-tlog` |  | 不要求 Rekor 透明日志条目（用于私有无密钥签名） |
| `--json` |  | 以 JSON 格式输出 |
| `--key` |  | 用于基于密钥验证的公钥（PEM） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 显示来源证明（未签名的证明按原样打印）
sbx kit provenance ghcr.io/org/my-kit:1.0

# 在打印之前验证签名的证明
sbx kit provenance \
--certificate-identity user@example.com \
--certificate-oidc-issuer https://accounts.google.com \
ghcr.io/org/my-kit:1.0
```
