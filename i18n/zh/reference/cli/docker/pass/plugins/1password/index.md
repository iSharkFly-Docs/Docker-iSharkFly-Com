---
title: docker pass plugins 1password
description: 管理 1Password SDK 插件。
---

# docker pass plugins 1password

**描述：** 管理 1Password SDK 插件。

**用法：** `docker pass plugins 1password`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间发生更改而不发出警告，或者可能在未来版本中完全删除。

## 描述

管理 `1password-sdk` 插件，该插件通过官方 1Password SDK 针对 1Password 解析密钥引用。

该插件使用 [服务账户令牌](https://developer.1password.com/docs/service-accounts/get-started/) 进行认证，该令牌范围限定为您要公开的密钥库。令牌存储在本地操作系统密钥链中。使用子命令安装令牌（并启用插件）或删除令牌（并禁用插件）。

通过此插件可访问的项目在以下任一条件下匹配：

- 原始 1Password 项目 ID，
- `<vault-id>/<title>`，
- `<vault-name>/<title>`，
- 原生 1Password secret-reference 路径（`<vault>/<item>/<field>` 或 `<vault>/<item>/<section>/<field>`），通过 SDK 直接解析，就像前缀 `op://` 一样。

基于标题的表单的匹配遵循 1Password 的规范化规则并且不区分大小写，因此现有的 `op://` 引用可以按原样重用。

## 示例

安装服务账户令牌并启用插件：

```sh
echo "$OP_SERVICE_ACCOUNT_TOKEN" | docker pass plugins 1password setup
```

删除令牌并禁用插件：

```sh
docker pass plugins 1password purge
```

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker pass plugins 1password purge`](/reference/cli/docker/pass/plugins/1password/purge) | 禁用插件并删除存储的 1Password 服务账户令牌。 |
| [`docker pass plugins 1password setup`](/reference/cli/docker/pass/plugins/1password/setup) | 设置 1Password 服务账户令牌并启用插件。 |
