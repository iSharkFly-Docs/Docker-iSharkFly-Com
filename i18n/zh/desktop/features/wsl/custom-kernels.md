---
title: WSL 上的自定义内核
description: 在 WSL 2 上的 Docker Desktop 中使用自定义内核
---

# WSL 上的自定义内核

> [!WARNING]
>
> 在 WSL 2 上的 Docker Desktop 中使用自定义内核未获得官方支持,可能会导致 Docker Desktop 启动或操作问题。

Docker Desktop 依赖于 Microsoft 分发的默认 WSL 2 Linux 内核中内置的几个内核功能。

但是,在某些情况下可能需要运行自定义内核;Docker Desktop 不会阻止它们的使用,并且一些用户报告成功使用它们。

## 如果必须使用自定义内核的建议

如果您选择使用自定义内核,请从 Microsoft 从其[官方仓库](https://github.com/microsoft/WSL2-Linux-Kernel)分发的内核树开始,然后在此基础上添加您需要的功能。

此外:
- 使用与最新 WSL2 版本分发的内核相同的内核版本。您可以通过在终端中运行 `wsl.exe --system uname -r` 来查找版本。
- 确保您的内核构建环境包含 `pahole`,并且其版本正确反映在相应的内核配置(`CONFIG_PAHOLE_VERSION`)中。
