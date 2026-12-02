---
title: docker scout push
description: 将镜像或镜像索引推送到 Docker Scout
---

# docker scout push

**描述：** 将镜像或镜像索引推送到 Docker Scout

**用法：** `docker scout push IMAGE`

## 描述

`docker scout push` 命令允许您将镜像或分析结果推送到 Docker Scout。


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--author` |  | 镜像作者的名称 |
| `--dry-run` |  | 不推送镜像但处理它 |
| `--org` |  | 镜像将被推送到的 Docker 组织的命名空间 |
| `-o`, `--output` |  | 将报告写入文件 |
| `--platform` |  | 要推送的镜像平台 |
| `--sbom` |  | 创建并上传 SBOM |
| `--secrets` |  | 扫描镜像中的密钥 |
| `--timestamp` |  | 镜像或标签创建的时间戳 |

## 示例

### 将镜像推送到 Docker Scout

```console
$ docker scout push --org my-org registry.example.com/repo:tag
```
