---
title: 在 Windows 上使用 WSL 2 通过 Docker Desktop 进行开发
description: 如何使用 Docker 和 WSL 2 进行开发以及了解 WSL 的 GPU 支持
---

# 在 Windows 上使用 WSL 2 通过 Docker Desktop 进行开发

以下部分描述了如何使用 Docker 和 WSL 2 开始开发您的应用程序。

为了获得最佳开发体验,请将代码存储在默认 Linux 发行版中。在 Docker Desktop 上启用 WSL 2 功能后,您可以开始在 Linux 发行版内使用代码,理想情况下 IDE 仍然在 Windows 中。如果您使用 [VS Code](https://code.visualstudio.com/download),则此工作流程很简单。

## 使用 Docker 和 WSL 2 进行开发

在开始之前,请确保已在 Docker Desktop 中的 **Settings** > **Resources** > **WSL Integration** 下启用了 WSL 2 集成。

1. 打开 VS Code 并安装 [WSL](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-wsl) 扩展。此扩展允许您使用 Linux 发行版中的远程服务器,而 IDE 客户端仍在 Windows 上。
2. 打开终端并输入:

    ```console
    $ wsl
    ```
3. 导航到项目目录,然后输入:

    ```console
    $ code .
    ```

    这将打开一个新的 VS Code 窗口,远程连接到您的默认 Linux 发行版,您可以在屏幕底部角落检查。


或者,您可以从 **开始**菜单打开默认 Linux 发行版,导航到项目目录,然后运行 `code .`
