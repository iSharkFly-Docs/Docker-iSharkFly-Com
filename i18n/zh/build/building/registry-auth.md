---
title: 注册中心认证
description: 按仓库和范围选择用于构建的注册中心凭据
---

# 注册中心认证

Buildx 使用 Docker 的凭据配置在为构建拉取镜像和推送构建结果时进行认证。在构建之前登录到注册中心：

```console
$ docker login registry.example.com
```

有关凭据存储和认证方法，请参阅 [`docker login` 参考](/reference/cli/docker/login)。

## 按仓库和范围选择凭据

Buildx 可以为特定的注册中心仓库和令牌范围加载单独的 Docker 凭据配置。当构建需要同一注册中心上不同仓库的不同凭据，或者用于拉取和推送请求时使用此功能。

将每个 Docker `config.json` 存储在 `$BUILDX_CONFIG/config/<registry>[/<repository>][@<scope>[,<scope>...]]` 下的目录中。如果未设置 `BUILDX_CONFIG`，请使用[配置目录查找顺序](/build/building/variables#buildx_config)。仓库路径必须与完整的仓库名称匹配。范围是注册中心令牌操作，例如 `pull` 和 `push`。

例如，默认配置目录可以包含：

```text
~/.docker/buildx/config/
└── registry.example.com/
    └── team/
        ├── app@pull/
        │   └── config.json
        └── app@pull,push/
            └── config.json
```

使用 Docker 凭据配置填充这些文件。例如，使用 Docker CLI 的 `--config` 标志将凭据存储在拉取配置目录中：

```console
$ docker --config \
    ~/.docker/buildx/config/registry.example.com/team/app@pull \
    login registry.example.com
```

为组合的 `pull,push` 范围使用不同的配置目录和凭据。Buildx 优先选择仓库特定的匹配而不是注册中心范围的匹配，然后优先选择具有更多范围操作的匹配。配置目录后缀中的每个操作必须存在于请求的范围中。

如果没有替代匹配，Buildx 使用正常的 Docker 凭据配置。当认证请求包含单个仓库范围时，应用替代匹配；涉及多个仓库的请求使用正常配置。

这是 Buildx 特定的兼容性机制。Docker 命令不会自动按仓库或范围选择这些配置。`--config` 示例仅选择 `docker login` 存储凭据的位置。
