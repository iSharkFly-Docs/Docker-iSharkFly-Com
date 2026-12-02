---
title: docker pass plugins 1password setup
description: 设置 1Password 服务账户令牌并启用插件。
---

# docker pass plugins 1password setup

**描述：** 设置 1Password 服务账户令牌并启用插件。

**用法：** `docker pass plugins 1password setup`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间发生更改而不发出警告，或者可能在未来版本中完全删除。

## 描述

在本地操作系统密钥链中存储 1Password [服务账户令牌](https://developer.1password.com/docs/service-accounts/get-started/)，并启用 `1password-sdk` 插件。

令牌从 STDIN 读取，并替换任何先前存储的令牌。一旦存储，密钥引擎将被要求启用插件，以便后续查找针对 1Password 解析。

服务账户令牌范围限定为固定的密钥库集；仅这些密钥库中的项目可通过插件访问。
