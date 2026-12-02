---
title: 卸载 Docker Desktop
description: 如何卸载 Docker Desktop
---

# 卸载 Docker Desktop

> [!WARNING]
>
> 卸载 Docker Desktop 会销毁本地机器上的 Docker 容器、镜像、卷和其他与 Docker 相关的数据，并删除应用程序生成的文件。要在卸载前保留重要数据，请参阅[备份和恢复数据](/desktop/settings-and-maintenance/backup-and-restore)部分。

<Tabs :tabs="[{label:'Windows',value:'Windows'},{label:'Mac',value:'Mac'},{label:'Ubuntu',value:'Ubuntu'},{label:'Debian',value:'Debian'},{label:'Fedora',value:'Fedora'},{label:'Arch',value:'Arch'}]">

<TabItem value="Windows">

#### 从图形界面卸载

1. 从 Windows **开始**菜单，选择**设置** > **应用** > **应用和功能**。
2. 从**应用和功能**列表中选择 **Docker Desktop**，然后选择**卸载**。
3. 选择**卸载**以确认您的选择。

#### 从命令行卸载

1. 找到安装程序：
   ```console
   # 所有用户安装
   $ C:\Program Files\Docker\Docker\Docker Desktop Installer.exe

   # 单用户安装（Beta）
   $ %LOCALAPPDATA%\Programs\DockerDesktop\Docker Desktop Installer.exe
   ```
2. 卸载 Docker Desktop。
 - 在 PowerShell 中运行：
    ```console
    $ Start-Process 'Docker Desktop Installer.exe' -Wait uninstall
    ```
 - 在命令提示符中运行：
    ```console
    $ start /w "" "Docker Desktop Installer.exe" uninstall
    ```

卸载 Docker Desktop 后，可能会保留一些残留文件，您可以手动删除这些文件：

```console
C:\ProgramData\Docker
C:\ProgramData\DockerDesktop
C:\Program Files\Docker
C:\Users\<your user name>\AppData\Local\Docker
C:\Users\<your user name>\AppData\Roaming\Docker
C:\Users\<your user name>\AppData\Roaming\Docker Desktop
C:\Users\<your user name>\.docker
```

</TabItem>

<TabItem value="Mac">

#### 从图形界面卸载

1. 打开 Docker Desktop。
2. 在 Docker Desktop 仪表板的右上角，选择**故障排除**图标。
3. 选择**卸载**。
4. 出现提示时，再次选择**卸载**进行确认。

然后您可以将 Docker 应用程序移至废纸篓。

#### 从命令行卸载

运行：

```console
$ /Applications/Docker.app/Contents/MacOS/uninstall
```

然后您可以将 Docker 应用程序移至废纸篓。

> [!NOTE]
> 使用 uninstall 命令卸载 Docker Desktop 时，您可能会遇到以下错误。
>
> ```console
> $ /Applications/Docker.app/Contents/MacOS/uninstall
> Password:
> Uninstalling Docker Desktop...
> Error: unlinkat /Users/<USER_HOME>/Library/Containers/com.docker.docker/.com.apple.containermanagerd.metadata.plist: > operation not permitted
> ```
>
> 在文件 `.com.apple.containermanagerd.metadata.plist` 或其父目录 `/Users/<USER_HOME>/Library/Containers/com.docker.docker/` 上会报告 operation not permitted 错误。可以忽略此错误，因为您已成功卸载 Docker Desktop。
> 您可以稍后通过允许您正在使用的终端应用程序的**完全磁盘访问权限**（**系统设置** > **隐私与安全性** > **完全磁盘访问权限**）来删除目录 `/Users/<USER_HOME>/Library/Containers/com.docker.docker/`。

卸载 Docker Desktop 后，可能会保留一些残留文件，您可以删除：

```console
$ rm -rf ~/Library/Group\ Containers/group.com.docker
$ rm -rf ~/.docker
```

</TabItem>

<TabItem value="Ubuntu">

卸载 Docker Desktop for Ubuntu：

1. 删除 Docker Desktop 应用程序。运行：

   ```console
   $ sudo apt remove docker-desktop
   ```

   这将删除 Docker Desktop 软件包本身，但不会删除其所有文件或设置。

2. 手动删除残留文件。

   ```console
   $ rm -r $HOME/.docker/desktop
   $ sudo rm /usr/local/bin/com.docker.cli
   $ sudo apt purge docker-desktop
   ```

   这将删除位于 `$HOME/.docker/desktop` 的配置和数据文件、位于 `/usr/local/bin/com.docker.cli` 的符号链接，并清除剩余的 systemd 服务文件。

3. 清理 Docker 配置设置。在 `$HOME/.docker/config.json` 中，删除 `credsStore` 和 `currentContext` 属性。

   这些条目告诉 Docker 凭据存储位置以及哪个上下文处于活动状态。如果它们在卸载 Docker Desktop 后仍然存在，可能会与将来的 Docker 设置发生冲突。

</TabItem>

<TabItem value="Debian">

卸载 Docker Desktop for Debian，运行：

1. 删除 Docker Desktop 应用程序：

   ```console
   $ sudo apt remove docker-desktop
   ```

   这将删除 Docker Desktop 软件包本身，但不会删除其所有文件或设置。

2. 手动删除残留文件。

   ```console
   $ rm -r $HOME/.docker/desktop
   $ sudo rm /usr/local/bin/com.docker.cli
   $ sudo apt purge docker-desktop
   ```

   这将删除位于 `$HOME/.docker/desktop` 的配置和数据文件、位于 `/usr/local/bin/com.docker.cli` 的符号链接，并清除剩余的 systemd 服务文件。

3. 清理 Docker 配置设置。在 `$HOME/.docker/config.json` 中，删除 `credsStore` 和 `currentContext` 属性。

   这些条目告诉 Docker 凭据存储位置以及哪个上下文处于活动状态。如果它们在卸载 Docker Desktop 后仍然存在，可能会与将来的 Docker 设置发生冲突。

</TabItem>

<TabItem value="Fedora">

卸载 Docker Desktop for Fedora：

1. 删除 Docker Desktop 应用程序。运行：

   ```console
   $ sudo dnf remove docker-desktop
   ```

   这将删除 Docker Desktop 软件包本身，但不会删除其所有文件或设置。

2. 手动删除残留文件。

   ```console
   $ rm -r $HOME/.docker/desktop
   $ sudo rm /usr/local/bin/com.docker.cli
   $ sudo dnf remove docker-desktop
   ```

   这将删除位于 `$HOME/.docker/desktop` 的配置和数据文件、位于 `/usr/local/bin/com.docker.cli` 的符号链接，并清除剩余的 systemd 服务文件。

3. 清理 Docker 配置设置。在 `$HOME/.docker/config.json` 中，删除 `credsStore` 和 `currentContext` 属性。

   这些条目告诉 Docker 凭据存储位置以及哪个上下文处于活动状态。如果它们在卸载 Docker Desktop 后仍然存在，可能会与将来的 Docker 设置发生冲突。

</TabItem>

<TabItem value="Arch">

卸载 Docker Desktop for Arch：

1. 删除 Docker Desktop 应用程序。运行：

   ```console
   $ sudo pacman -Rns docker-desktop
   ```

   这将删除 Docker Desktop 软件包及其配置文件以及其他软件包不需要的依赖项。

2. 手动删除残留文件。

   ```console
   $ rm -r $HOME/.docker/desktop
   ```

   这将删除位于 `$HOME/.docker/desktop` 的配置和数据文件。

3. 清理 Docker 配置设置。在 `$HOME/.docker/config.json` 中，删除 `credsStore` 和 `currentContext` 属性。

   这些条目告诉 Docker 凭据存储位置以及哪个上下文处于活动状态。如果它们在卸载 Docker Desktop 后仍然存在，可能会与将来的 Docker 设置发生冲突。

</TabItem>

</Tabs>
