---
title: 卸载 Docker Compose
description: 如何卸载 Docker Compose
---

# 卸载 Docker Compose

如何卸载 Docker Compose 取决于它的安装方式。本指南涵盖以下卸载说明：

- 通过 Docker Desktop 安装的 Docker Compose
- 作为 CLI 插件安装的 Docker Compose

## 使用 Docker Desktop 卸载 Docker Compose

如果您想卸载 Docker Compose 并且已安装 Docker Desktop，请参阅[卸载 Docker Desktop](/desktop/uninstall)。

> [!WARNING]
>
> 除非您在该特定环境中安装了其他 Docker 实例，否则卸载 Docker Desktop 会删除所有 Docker 组件，包括 Docker Engine、Docker CLI 和 Docker Compose。

## 卸载 Docker Compose CLI 插件

如果您通过包管理器安装了 Docker Compose，运行：

在 Ubuntu 或 Debian 上：

   ```console
   $ sudo apt-get remove docker-compose-plugin
   ```
在基于 RPM 的发行版上：

   ```console
   $ sudo yum remove docker-compose-plugin
   ```

### 手动安装的

如果您手动安装了 Docker Compose（使用 curl），通过删除二进制文件来移除它：

   ```console
   $ rm $DOCKER_CONFIG/cli-plugins/docker-compose
   ```

### 为所有用户删除

如果为所有用户安装，请从系统目录中删除它：

   ```console
   $ rm /usr/local/lib/docker/cli-plugins/docker-compose
   ```

> [!NOTE]
>
> 如果使用前面的任一方法出现 **Permission denied** 错误，说明您没有删除
> Docker Compose 所需的权限。要强制删除，请在前面的任一命令前加上 `sudo` 并再次运行。

### 检查 Compose CLI 插件的位置

要检查 Compose 的安装位置，使用：

```console
$ docker info --format '{{range .ClientInfo.Plugins}}{{if eq .Name "compose"}}{{.Path}}{{end}}{{end}}'
```
