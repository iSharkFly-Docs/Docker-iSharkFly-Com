---
title: docker buildx
description: Docker Buildx
---

# docker buildx

**描述：** Docker Buildx

**用法：** `docker buildx`

## 描述

使用 BuildKit 扩展构建功能

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--builder` |  | 覆盖配置的构建器实例 |
| `-D`, `--debug` |  | 启用调试日志 |

## 示例

### 覆盖配置的构建器实例 (--builder) {#builder}

您还可以使用 `BUILDX_BUILDER` 环境变量。

### 启用默认策略

设置 `BUILDX_DEFAULT_POLICY=1` 以启用 Buildx 的内置源策略。该策略验证 Docker 管理的镜像的签名标签，包括 BuildKit 构建器镜像和 Dockerfile 前端。未标记的摘要引用和托管仓库外的镜像保持不变。包含摘要的标记引用仍会验证其发布身份。

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker buildx bake`](/reference/cli/docker/buildx/bake) | 从文件构建 |
| [`docker buildx build`](/reference/cli/docker/buildx/build) | 启动构建 |
| [`docker buildx create`](/reference/cli/docker/buildx/create) | 创建新的构建器实例 |
| [`docker buildx dap`](/reference/cli/docker/buildx/dap/) | 启动与调试适配器协议兼容的调试器 |
| [`docker buildx debug`](/reference/cli/docker/buildx/debug/) | 启动调试器 |
| [`docker buildx dial-stdio`](/reference/cli/docker/buildx/dial-stdio) | 将当前 stdio 流代理到构建器实例 |
| [`docker buildx du`](/reference/cli/docker/buildx/du) | 磁盘使用情况 |
| [`docker buildx history`](/reference/cli/docker/buildx/history/) | 处理构建记录的命令 |
| [`docker buildx imagetools`](/reference/cli/docker/buildx/imagetools/) | 在注册表中处理镜像的命令 |
| [`docker buildx inspect`](/reference/cli/docker/buildx/inspect) | 检查当前构建器实例 |
| [`docker buildx ls`](/reference/cli/docker/buildx/ls) | 列出构建器实例 |
| [`docker buildx policy`](/reference/cli/docker/buildx/policy/) | 用于处理构建策略的命令 |
| [`docker buildx prune`](/reference/cli/docker/buildx/prune) | 删除构建缓存 |
| [`docker buildx replay`](/reference/cli/docker/buildx/replay/) | 从其来源重放构建 |
| [`docker buildx rm`](/reference/cli/docker/buildx/rm) | 删除一个或多个构建器实例 |
| [`docker buildx stop`](/reference/cli/docker/buildx/stop) | 停止构建器实例 |
| [`docker buildx use`](/reference/cli/docker/buildx/use) | 设置当前构建器实例 |
| [`docker buildx version`](/reference/cli/docker/buildx/version) | 显示 buildx 版本信息 |
