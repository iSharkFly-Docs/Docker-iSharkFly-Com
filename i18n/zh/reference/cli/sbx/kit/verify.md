---
title: sbx kit verify
description: 验证工具包制品的签名
---

# sbx kit verify

**描述：** 验证工具包制品的签名

**用法：** `sbx kit verify REFERENCE [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

验证工具包制品的 cosign 兼容签名。

对于本地目录，会根据工具包内容检查 kit.sig.bundle 附属文件。对于 git 引用，会克隆仓库并以相同方式检查其提交的 kit.sig.bundle 附属文件。对于 OCI 引用，会根据工具包清单检查作为 OCI 引用者附加的签名。

使用 --key 根据 PEM 公钥验证基于密钥的签名。对于无密钥签名，使用 --certificate-identity（或 --certificate-identity-regexp）和 --certificate-oidc-issuer（或 --certificate-oidc-issuer-regexp）提供接受的签名者身份。

传递 --insecure-ignore-tlog 验证使用 --tlog-upload=false 制作的私有无密钥签名：它放弃对 Rekor 透明日志条目的要求，转而依赖时间戳机构时间戳。它对基于密钥的验证没有影响。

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
# 验证基于密钥的签名
sbx kit verify --key cosign.pub ghcr.io/org/my-kit:1.0

# 通过身份验证无密钥签名
sbx kit verify \
--certificate-identity user@example.com \
--certificate-oidc-issuer https://accounts.google.com \
./my-kit/
```
