---
title: UID/GID 映射
description: 在 rootless 模式下容器 UID 和 GID 如何映射到主机
---

# UID/GID 映射

Rootless 模式和 [`userns-remap` 模式](/engine/security/userns-remap)将容器 UID 和 GID 映射到主机的方式不同。

- 在 `userns-remap` 模式下，容器 UID `0` 映射到 `/etc/subuid` 中为重映射用户列出的第一个从属 UID，容器 UID `n` 映射到 `subuid + n`。
- 在 rootless 模式下，容器 UID `0` 映射到运行 rootless Docker 的用户的主机 UID（`id -u` 的结果）；容器 UID `n`（对于 `n >= 1`）映射到 `subuid + (n - 1)`。

GID 使用 `/etc/subgid` 遵循相同的规则。

在绑定挂载目录上设置文件权限时，这种差异很重要：在 rootless 模式下，主机用户拥有的文件在容器内显示为 `root` 拥有。
