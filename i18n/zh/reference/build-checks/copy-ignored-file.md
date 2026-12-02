---
title: CopyIgnoredFile
description: 尝试复制被 .dockerignore 排除的文件
---

# CopyIgnoredFile

## 输出

```text
Attempting to Copy file "./tmp/Dockerfile" that is excluded by .dockerignore
```

## 描述

当您在 Dockerfile 中使用 Add 或 Copy 指令时,应确保要复制到镜像中的文件与 `.dockerignore` 中的模式不匹配。

与 `.dockerignore` 文件中的模式匹配的文件在构建镜像时不会出现在镜像的上下文中。尝试复制或添加上下文中缺失的文件将导致构建错误。

## 示例

给定以下 `.dockerignore` 文件:

```text
*/tmp/*
```

❌ 错误: 尝试复制被 .dockerignore 排除的文件 "./tmp/Dockerfile"

```dockerfile
FROM scratch
COPY ./tmp/helloworld.txt /helloworld.txt
```

✅ 正确: 复制未被 .dockerignore 排除的文件

```dockerfile
FROM scratch
COPY ./forever/helloworld.txt /helloworld.txt
```
