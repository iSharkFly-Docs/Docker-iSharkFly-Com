---
title: docker trust signer add
description: 添加签名者
---

# docker trust signer add

**描述：** 添加签名者

**用法：** `docker trust signer add OPTIONS NAME REPOSITORY [REPOSITORY...] `

## 描述

`docker trust signer add` 将签名者添加到已签名的仓库。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--key` |  | 签名者公钥文件的路径 |

## 示例

### 向仓库添加签名者

要将新签名者 `alice` 添加到此仓库：

```console
$ docker trust inspect --pretty example/trust-demo

No signatures for example/trust-demo


List of signers and their keys:

SIGNER              KEYS
bob                 5600f5ab76a2

Administrative keys for example/trust-demo:
Repository Key: 642692c14c9fc399da523a5f4e24fe306a0a6ee1cc79a10e4555b3c6ab02f71e
Root Key:       3cb2228f6561e58f46dbc4cda4fcaff9d5ef22e865a94636f82450d1d2234949
```

使用 `docker trust signer add` 添加 `alice`：

```console
$ docker trust signer add alice example/trust-demo --key alice.crt
  Adding signer "alice" to example/trust-demo...
  Enter passphrase for repository key with ID 642692c:
Successfully added signer: alice to example/trust-demo
```

`docker trust inspect --pretty` 现在将 `alice` 列为有效签名者：

```console
$ docker trust inspect --pretty example/trust-demo

No signatures for example/trust-demo


List of signers and their keys:

SIGNER              KEYS
alice               05e87edcaecb
bob                 5600f5ab76a2

Administrative keys for example/trust-demo:
Repository Key: 642692c14c9fc399da523a5f4e24fe306a0a6ee1cc79a10e4555b3c6ab02f71e
Root Key:       3cb2228f6561e58f46dbc4cda4fcaff9d5ef22e865a94636f82450d1d2234949
```
