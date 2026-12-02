---
title: docker buildx imagetools
description: 在注册表中处理镜像的命令
---

# docker buildx imagetools

**描述：** 在注册表中处理镜像的命令

**用法：** `docker buildx imagetools`

## 描述

`imagetools` 命令包含用于在容器注册表中处理清单列表的子命令。这些命令对于检查清单以检查多平台配置和证明非常有用。

## 示例

### 覆盖配置的构建器实例 (--builder) {#builder}

与 [`buildx --builder`](/reference/cli/docker/buildx/#builder) 相同。

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker buildx imagetools create`](/reference/cli/docker/buildx/imagetools/create) | 基于源镜像创建新镜像 |
| [`docker buildx imagetools inspect`](/reference/cli/docker/buildx/imagetools/inspect) | 显示注册表中镜像的详细信息 |
