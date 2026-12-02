---
title: docker pass plugins
description: 管理密钥引擎插件。
---

# docker pass plugins

**描述：** 管理密钥引擎插件。

**用法：** `docker pass plugins`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间发生更改而不发出警告，或者可能在未来版本中完全删除。

## 描述

管理密钥引擎用于解析密钥引用的插件。

每个插件通过模式声明其范围，引擎将每个查找路由到其模式与请求的标识符匹配的插件。使用 `**` 注册的插件接收每个请求，而范围限定为 `docker/auth/**` 的插件仅服务于 Docker 认证查找。

使用子命令检查已注册的插件及其当前状态，在运行时启用或禁用可配置插件，以及设置或清除特定于插件的凭据（例如 1Password 服务账户令牌）。

## 示例

列出所有已注册的插件及其状态：

```sh
docker pass plugins ls
```

启用或禁用可配置插件：

```sh
docker pass plugins enable 1password-cli
docker pass plugins disable 1password-cli
```

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker pass plugins 1password`](/reference/cli/docker/pass/plugins/1password/) | 管理 1Password SDK 插件。 |
| [`docker pass plugins disable`](/reference/cli/docker/pass/plugins/disable) | 禁用密钥引擎插件。 |
| [`docker pass plugins enable`](/reference/cli/docker/pass/plugins/enable) | 启用密钥引擎插件。 |
| [`docker pass plugins ls`](/reference/cli/docker/pass/plugins/ls) | 列出已注册的密钥引擎插件。 |
