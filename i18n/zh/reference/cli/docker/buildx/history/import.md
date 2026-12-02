---
title: docker buildx history import
description: 将构建记录导入 Docker Desktop
---

# docker buildx history import

**描述：** 将构建记录导入 Docker Desktop

**用法：** `docker buildx history import [OPTIONS] -`

## 描述

将构建记录从 `.dockerbuild` 存档导入 Docker Desktop。这使您可以查看、检查和分析在其他环境或 CI 管道中创建的构建。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-f`, `--file` |  | 从文件路径导入 |

## 示例

### 从标准输入导入 `.dockerbuild` 存档

```console
docker buildx history import < mybuild.dockerbuild
```

### 从文件导入构建存档 (--file) {#file}

```console
docker buildx history import --file ./artifacts/backend-build.dockerbuild
```

### 手动打开构建

默认情况下，`import` 命令会自动在 Docker Desktop 中打开导入的构建。除非您要打开特定构建或稍后重新打开它，否则不需要运行 `open`。

如果您已导入多个构建，您可以手动打开一个：

```console
docker buildx history open ci-build
```
