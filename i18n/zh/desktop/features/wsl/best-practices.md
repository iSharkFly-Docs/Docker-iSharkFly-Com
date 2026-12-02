---
title: Windows 上 Docker Desktop 的 WSL 2 最佳实践
description: 使用 WSL 2 在 Docker Desktop 上的最佳实践
---

# Windows 上 Docker Desktop 的 WSL 2 最佳实践

本页面介绍在 Windows 上使用 WSL 2 运行 Docker Desktop 时的建议,包括版本要求和文件系统性能。

## 保持 WSL 更新

始终使用最新版本的 WSL。

至少必须使用 WSL 版本 2.1.5,否则 Docker Desktop 可能无法按预期工作。此外,如果您打算使用增强容器隔离,请确保使用 WSL 版本 2.6 或更高版本。这是必需的,因为 ECI 依赖于至少 6.3.0 的 Linux 内核版本,而 WSL 2.6+ 捆绑了 Linux 内核版本 6.6。测试、开发和文档基于最新的内核版本。旧版本的 WSL 可能导致:
- Docker Desktop 定期挂起或在升级时挂起
- 通过 SCCM 部署失败
- `vmmem.exe` 消耗所有内存
- 网络过滤器策略全局应用,而不是应用于特定对象
- 容器的 GPU 失败

## 使用绑定挂载优化文件系统性能

要在绑定挂载文件时充分利用文件系统性能,请存储源代码和其他绑定挂载到 Linux 容器中的数据。例如,使用 `docker run -v <host-path>:<container-path>` 在 Linux 文件系统中,而不是 Windows 文件系统中。您还可以参考 [Microsoft 的建议](https://learn.microsoft.com/en-us/windows/wsl/compare-versions)。

只有当原始文件存储在 Linux 文件系统中时,Linux 容器才会接收文件更改事件("inotify 事件")。例如,一些 Web 开发工作流程依赖 inotify 事件在文件更改时自动重新加载。

从 Linux 文件系统绑定挂载文件时,性能要高得多,而不是从 Windows 主机文件系统访问。因此,避免使用 `docker run -v /mnt/c/users:/users`,其中 `/mnt/c` 从 Windows 挂载。

相反,从 Linux shell 使用类似 `docker run -v ~/my-project:/sources <my-image>` 的命令,其中 `~` 由 Linux shell 扩展为 `$HOME`。

## 限制 CPU 和内存使用

如果您担心 CPU 或内存使用,请对分配给 [WSL 2 实用程序 VM](https://learn.microsoft.com/en-us/windows/wsl/wsl-config#global-configuration-options-with-wslconfig) 的内存、CPU 和交换大小配置限制。
