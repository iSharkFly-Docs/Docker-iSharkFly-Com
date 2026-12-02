---
title: 安装 Docker 沙盒
description: 在 macOS、Windows 或 Linux 上安装 sbx CLI 并登录 Docker 沙盒。
---

# 安装 Docker 沙盒

安装 `sbx` CLI 以在本地或云沙盒中运行 AI 编程代理。您不需要 Docker Desktop 或 Docker Engine 来使用 `sbx`。云沙盒需要 0.45.0 或更高版本才能使用这些指南中的工作流程。

## 前提条件

操作系统和处理器要求适用于 CLI 安装。虚拟机监控程序和 KVM 设置仅在运行本地沙盒时需要。有关云账户要求，请参阅[云沙盒](/ai/sandboxes/cloud/#prerequisites)。

### macOS

- macOS Sonoma 14 或更高版本
- Apple 芯片

### Windows

- Windows 11
- 64 位 Intel 或 AMD 处理器
- 本地沙盒需要 Windows 虚拟机监控程序平台

要运行本地沙盒，请打开提升权限的 PowerShell 提示符并启用 Windows 虚拟机监控程序平台：

```powershell
Enable-WindowsOptionalFeature -Online -FeatureName HypervisorPlatform -All
```

### Linux

- Ubuntu 24.04 或更高版本
- 64 位 Intel 或 AMD 处理器，或 64 位 Arm 处理器
- 对于本地沙盒，CPU 支持并启用 KVM 硬件虚拟化，且您的用户账户在 `kvm` 组中

要在虚拟机或虚拟桌面基础设施环境中运行本地沙盒，该环境必须支持嵌套虚拟化。云沙盒不需要此设置。

对于本地沙盒，验证 KVM 是否可用：

```console
$ lsmod | grep kvm
```

正常工作的设置会在输出中显示 `kvm_intel`、`kvm_amd`、`kvm_arm64` 或 `kvm`。如果输出为空，运行 `kvm-ok` 进行诊断。本地沙盒运行时需要 KVM 才能启动。

将您的用户添加到 `kvm` 组：

```console
$ sudo usermod -aG kvm $USER
```

注销并重新登录，或运行 `newgrp kvm`，使组更改生效。

## 在 macOS 上安装

使用 Homebrew 安装 `sbx`：

```console
$ brew trust docker/tap
$ brew install docker/tap/sbx
```

## 在 Windows 上安装

### 为当前用户安装

使用 Windows 包管理器安装 `sbx`：

```powershell
winget install -h Docker.sbx
```

WinGet 在 `%LOCALAPPDATA%\DockerSandboxes` 中安装每用户 `DockerSandboxes.msi` 包，并将其 `bin` 目录添加到您的用户 `PATH`。您可以在没有管理员权限的情况下安装它。

### 为所有用户安装

对于管理员管理的部署，从 [Docker 沙盒发布](https://github.com/docker/sbx-releases/releases)下载 `DockerSandboxesMachine.msi`。从提升权限的 PowerShell 提示符静默安装包：

```powershell
msiexec.exe /i DockerSandboxesMachine.msi /quiet
```

机器范围的包安装在 `%ProgramFiles%\DockerSandboxes` 中，并将其 `bin` 目录添加到系统 `PATH`。

如果另一个用户会话中的 `sbx` 守护进程正在使用已安装的文件，机器范围的升级可能需要重启 Windows。

## 在 Ubuntu 上安装

> [!NOTE]
>
> Docker 不测试或支持 Docker 沙盒在 Ubuntu 衍生版本上的运行，如 Linux Mint 和 Pop!_OS。便捷脚本可能在这些发行版上配置不正确的包仓库。

您可以安装带有 Docker Engine 的 `sbx` 或仅安装 `sbx` 包。

### 安装 Docker Engine 和 SBX

使用 `SBX=1` 运行 Docker 的便捷脚本以同时安装 Docker Engine 和 `docker-sbx` 包：

```console
$ curl -fsSL https://get.docker.com | sudo SBX=1 sh
```

### 仅安装 SBX

要在主机上安装 `sbx` 而不安装 Docker Engine，请添加 Docker 的 `apt` 仓库并安装 `docker-sbx` 包：

```console
$ curl -fsSL https://get.docker.com | sudo REPO_ONLY=1 sh
$ sudo apt install docker-sbx
```

## 从发布工件安装

要从包或归档文件安装 `sbx`，请按照[手动安装说明](https://github.com/docker/sbx-releases#manual-install-from-release-artifacts)操作。Linux 发布工件的可用性并不表示 Docker 测试或支持相应的发行版。

## 登录

登录 Docker：

```console
$ sbx login
```

该命令打开浏览器进行 Docker OAuth。有关为什么需要登录以及 Docker 如何处理您的数据，请参阅[常见问题](/ai/sandboxes/faq)。

对于没有浏览器的 CI 或无头环境，请参阅[使用个人访问令牌登录](/ai/sandboxes/workflows/automation)。

登录后，[运行您的第一个本地沙盒](/ai/sandboxes/get-started)或[开始使用云沙盒](/ai/sandboxes/cloud/#get-started)。
