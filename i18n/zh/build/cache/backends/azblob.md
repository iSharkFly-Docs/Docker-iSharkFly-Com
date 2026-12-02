---
title: Azure Blob 存储缓存
description: 使用 Azure Blob 存储管理构建缓存
---

# Azure Blob 存储缓存

> **可用性:** 实验性

`azblob` 缓存存储将生成的构建缓存上传到 [Azure 的 Blob 存储服务](https://azure.microsoft.com/en-us/services/storage/blobs/)。

默认的 `docker` 驱动不支持此缓存存储后端。要使用此功能,请使用不同的驱动创建新的构建器。有关更多信息,请参阅[构建驱动](/build/builders/drivers/)。

## 概要

```console
$ docker buildx build --push -t <registry>/<image> \
  --cache-to type=azblob,name=<cache-image>[,parameters...] \
  --cache-from type=azblob,name=<cache-image>[,parameters...] .
```

下表描述了可以传递给 `--cache-to` 和 `--cache-from` 的可用 CSV 参数。

| 名称                | 选项                    | 类型        | 默认值  | 描述                                               |
| ------------------- | ----------------------- | ----------- | ------- | -------------------------------------------------- |
| `name`              | `cache-to`,`cache-from` | String      |         | 必需。缓存镜像的名称。                             |
| `account_url`       | `cache-to`,`cache-from` | String      |         | 存储账户的基础 URL。                               |
| `secret_access_key` | `cache-to`,`cache-from` | String      |         | Blob 存储账户密钥,请参阅[身份验证][1]。           |
| `mode`              | `cache-to`              | `min`,`max` | `min`   | 要导出的缓存层,请参阅[缓存模式][2]。              |
| `ignore-error`      | `cache-to`              | Boolean     | `false` | 忽略因缓存导出失败而导致的错误。                   |

[1]: #authentication
[2]: /build/cache/backends/#cache-mode

## 身份验证

如果未指定 `secret_access_key`,则从 BuildKit 服务器上的环境变量中读取,遵循 [Azure Go SDK](https://docs.microsoft.com/en-us/azure/developer/go/azure-sdk-authentication) 的方案。环境变量从服务器读取,而不是从 Buildx 客户端读取。

## 延伸阅读

有关缓存的介绍,请参阅 [Docker 构建缓存](/build/cache/)。

有关 `azblob` 缓存后端的更多信息,请参阅 [BuildKit README](https://github.com/moby/buildkit#azure-blob-storage-cache-experimental)。
