---
title: docker buildx history open
description: 在 Docker Desktop 中打开构建记录
---

# docker buildx history open

**描述：** 在 Docker Desktop 中打开构建记录

**用法：** `docker buildx history open [OPTIONS] [REF]`

## 描述

在 Docker Desktop 中打开构建记录以进行可视化检查。这要求在主机上安装并运行 Docker Desktop。

## 示例

### 在 Docker Desktop 中打开最近的构建

```console
docker buildx history open
```

默认情况下，这会打开当前构建器上最近的构建。

### 打开特定构建

```console
# 使用构建 ID
docker buildx history open qu2gsuo8ejqrwdfii23xkkckt

# 或使用相对偏移量
docker buildx history open ^1
```
