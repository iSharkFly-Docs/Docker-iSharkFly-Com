---
title: docker trust inspect
description: 返回关于密钥和签名的低级信息
---

# docker trust inspect

**描述：** 返回关于密钥和签名的低级信息

**用法：** `docker trust inspect IMAGE[:TAG] [IMAGE[:TAG]...]`

## 描述

`docker trust inspect` 提供有关已签名仓库的低级 JSON 信息。这包括所有已签名的镜像标签、谁签名了它们以及谁可以签名新标签。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--pretty` |  | 以人类友好的格式打印信息 |

## 示例

### 获取单个镜像标签的签名低级详细信息

使用 `docker trust inspect` 获取有关镜像的信任信息。以下示例打印 `alpine:latest` 镜像的信任信息：

```console
$ docker trust inspect alpine:latest
```

输出为 JSON 格式，例如：

```json
[
  {
    "Name": "alpine:latest",
    "SignedTags": [
      {
        "SignedTag": "latest",
        "Digest": "d6bfc3baf615dc9618209a8d607ba2a8103d9c8a405b3bd8741d88b4bef36478",
        "Signers": [
          "Repo Admin"
        ]
      }
    ],
    "Signers": [],
    "AdministrativeKeys": [
      {
        "Name": "Repository",
        "Keys": [
            {
                "ID": "5a46c9aaa82ff150bb7305a2d17d0c521c2d784246807b2dc611f436a69041fd"
            }
        ]
      },
      {
        "Name": "Root",
        "Keys": [
            {
                "ID": "a2489bcac7a79aa67b19b96c4a3bf0c675ffdf00c6d2fabe1a5df1115e80adce"
            }
        ]
      }
    ]
  }
]
```

`SignedTags` 键将列出 `SignedTag` 名称、其 `Digest` 以及负责签名的 `Signers`。

`AdministrativeKeys` 将列出 `Repository` 和 `Root` 密钥。

如果通过其他 `docker trust` 命令为仓库设置了签名者，`docker trust inspect` 将包含一个 `Signers` 键。

如果镜像标签未签名或不可用，`docker trust inspect` 不会显示任何已签名的标签。

```console
$ docker trust inspect unsigned-img

no signatures or cannot access unsigned-img
```

但是，如果同一镜像仓库中的其他标签已签名，`docker trust inspect` 会报告相关的密钥信息。

### 获取仓库中所有镜像标签的签名详细信息

如果未指定标签，`docker trust inspect` 将报告仓库中所有已签名标签的详细信息。

### 获取多个镜像的签名详细信息

`docker trust inspect` 可以接受多个仓库和镜像作为参数，并以有序列表的形式报告结果。

### 格式化

您可以使用 `--pretty` 选项以人类可读的格式打印检查输出，而不是默认的 JSON 输出。

### 获取单个镜像标签的签名详细信息

```console
$ docker trust inspect --pretty alpine:latest

SIGNED TAG          DIGEST                                                             SIGNERS
latest              1072e499f3f655a032e88542330cf75b02e7bdf673278f701d7ba61629ee3ebe   (Repo Admin)

Administrative keys for alpine:latest:
Repository Key: 5a46c9aaa82ff150bb7305a2d17d0c521c2d784246807b2dc611f436a69041fd
Root Key:       a2489bcac7a79aa67b19b96c4a3bf0c675ffdf00c6d2fabe1a5df1115e80adce
```

`SIGNED TAG` 是具有唯一内容可寻址 `DIGEST` 的已签名镜像标签。`SIGNERS` 列出了所有已签名的实体。

列出的管理密钥指定了信任的根密钥以及管理仓库密钥。这些密钥负责修改签名者和为已签名仓库轮换密钥。
