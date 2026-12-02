---
title: 快速安装 Docker Sandboxes
description: 安装 sbx CLI，登录并准备在 Docker Sandbox 中运行 AI 编码代理。
---

# 快速安装 Docker Sandboxes

安装 `sbx` CLI 以在本地或云端沙箱中运行编码代理。不需要 Docker Desktop 和 Docker Engine。

## 安装 CLI

<Tabs :tabs="[{label:'macOS',value:'macOS'},{label:'Windows',value:'Windows'},{label:'Ubuntu',value:'Ubuntu'}]">

<TabItem value="macOS">

需要 Apple silicon 上的 macOS Sonoma 14 或更高版本，并安装 Homebrew。

```console
$ brew trust docker/tap
$ brew install docker/tap/sbx
```

</TabItem>

<TabItem value="Windows">

需要在 64 位 Intel 或 AMD 处理器上运行 Windows 11。使用 Windows 包管理器为您的用户账户安装：

```powershell
winget install -h Docker.sbx
```

安装后打开终端，以便它获取更新的 `PATH`。

</TabItem>

<TabItem value="Ubuntu">

需要在 64 位 Intel、AMD 或 Arm 处理器上运行 Ubuntu 24.04 或更高版本。添加 Docker 的软件包仓库，然后安装 `sbx`：

```console
$ curl -fsSL https://get.docker.com | sudo REPO_ONLY=1 sh
$ sudo apt install docker-sbx
```

</TabItem>

</Tabs>

本地沙箱还需要硬件虚拟化。在启动本地沙箱之前，请按照[平台先决条件](/ai/sandboxes/install#prerequisites)在需要的地方设置 Windows Hypervisor Platform 或 KVM。云端沙箱不需要本地虚拟化。

有关手动下载、全机范围部署和故障排除，请参阅[完整 Sandboxes 安装说明](/ai/sandboxes/install)。

## 检查安装并登录

```console
$ sbx version
$ sbx login
```

登录命令会打开浏览器以登录到 Docker。
