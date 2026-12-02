---
title: docker compose build
description: 构建或重新构建服务
---

# docker compose build

**描述：** 构建或重新构建服务

**用法：** `docker compose build [OPTIONS] [SERVICE...]`

## 描述

服务会被构建一次，然后默认标记为 `project-service`。

如果 Compose 文件指定了
[image](https://github.com/compose-spec/compose-spec/blob/main/spec.md#image) 名称，
镜像将使用该名称进行标记，并预先替换任何变量。参见
[变量插值](https://github.com/compose-spec/compose-spec/blob/main/spec.md#interpolation)。

如果您更改了服务的 `Dockerfile` 或其构建目录的内容，
运行 `docker compose build` 来重新构建它。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--build-arg` |  | 为服务设置构建时变量 |
| `--builder` |  | 设置要使用的构建器 |
| `--check` |  | 检查构建配置 |
| `-m`, `--memory` |  | 为构建容器设置内存限制。BuildKit 不支持。 |
| `--no-cache` |  | 构建镜像时不使用缓存 |
| `--print` |  | 打印等效的 bake 文件 |
| `--provenance` |  | 添加来源证明 |
| `--pull` |  | 始终尝试拉取镜像的较新版本 |
| `--push` |  | 推送服务镜像 |
| `-q`, `--quiet` |  | 抑制构建输出 |
| `--sbom` |  | 添加 SBOM 证明 |
| `--ssh` |  | 设置构建服务镜像时使用的 SSH 身份验证。（使用 'default' 来使用您的默认 SSH 代理） |
| `--with-dependencies` |  | 也构建依赖项（传递性） |
