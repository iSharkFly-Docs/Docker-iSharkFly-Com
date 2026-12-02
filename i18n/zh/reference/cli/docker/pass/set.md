---
title: docker pass set
description: 设置密钥
---

# docker pass set

**描述：** 设置密钥

**用法：** `docker pass set id[=value] [flags]`

## 描述

在本地操作系统密钥链中存储密钥。密钥值可以内联提供（`NAME=VALUE`）或通过 STDIN 管道传入。

当具有相同 id 的密钥已存在时的行为取决于平台：
  - macOS (Keychain)：命令将失败并显示重复项错误。
  - Linux (Secret Service) 和 Windows (Credential Manager)：现有值将被静默覆盖。

传递 `--force` 以覆盖现有密钥。在 Linux 和 Windows 上，替换操作以原子方式执行。在 macOS 上，Keychain API 需要执行删除然后添加的序列操作。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--force` |  | 如果密钥已存在则覆盖 |
| `--metadata` |  | 非敏感的 key=value 元数据（可重复） |

## 示例

### 设置密钥

```console
$ docker pass set POSTGRES_PASSWORD=my-secret-password
```

### 或通过 STDIN 传递密钥

```console
$ echo my-secret-password > pwd.txt
$ cat pwd.txt | docker pass set POSTGRES_PASSWORD
```

### 设置带元数据的密钥

```console
$ docker pass set POSTGRES_PASSWORD=my-secret-password --metadata owner=alice --metadata expiry=2027-03-01
```

### 或通过 STDIN 传递包含密钥和元数据的 JSON 负载

```console
$ echo '{"secret":"my-secret-password","metadata":{"owner":"alice"}}' | docker pass set POSTGRES_PASSWORD
```

### 覆盖现有密钥

```console
$ docker pass set POSTGRES_PASSWORD=new-secret-password --force
```
