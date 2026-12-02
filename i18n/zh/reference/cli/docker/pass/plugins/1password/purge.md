---
title: docker pass plugins 1password purge
description: 禁用插件并删除存储的 1Password 服务账户令牌。
---

# docker pass plugins 1password purge

**描述：** 禁用插件并删除存储的 1Password 服务账户令牌。

**用法：** `docker pass plugins 1password purge`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间发生更改而不发出警告，或者可能在未来版本中完全删除。

## 描述

在正在运行的 secrets-engine 守护进程上禁用 `1password-sdk` 插件，并从本地操作系统密钥链中删除服务账户令牌。

清除后，插件不再参与密钥解析，令牌也从本地存储中删除。再次运行 `setup` 以重新启用它。
