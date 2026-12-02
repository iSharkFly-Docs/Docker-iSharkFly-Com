---
title: Docker Desktop 故障排除
description: 了解如何诊断和排除 Docker Desktop 故障，以及如何检查日志。
outline:
  - 2
  - 2
---

# Docker Desktop 故障排除

此页面包含有关如何诊断和排除 Docker Desktop 故障以及如何检查日志的信息。

## 故障排除菜单

要导航到**故障排除**，可以：

- 选择 Docker 菜单 Docker menu ![whale menu](/assets/desktop/images/whale-x.svg)，然后选择**故障排除**。
- 选择 Docker Desktop 仪表板右上角附近的**问号**图标。

**故障排除**菜单包含以下选项：

- **重启 Docker Desktop**

- **支持**

- **重置 Kubernetes 集群**。选择此选项可删除所有堆栈和 Kubernetes 资源。有关更多信息，请参阅 [Kubernetes](/desktop/settings-and-maintenance/settings#kubernetes)。

- **清理数据**。磁盘镜像重置会销毁机器本地的所有 Docker 容器和镜像，但保留所有设置。

- **恢复出厂设置**：选择此选项可将 Docker Desktop 上的所有选项重置为初始状态，与首次安装 Docker Desktop 时相同。

如果您是 Mac 用户，您还可以选择从系统中**卸载** Docker Desktop。

## 诊断

> [!NOTE]
>
> 收集诊断信息可能需要几分钟。在收集诊断信息时不要关闭 Docker Desktop。

### 从应用程序诊断

1. 从**故障排除**中选择**获取支持**。这会打开应用内支持页面并开始收集诊断信息。
2. 诊断收集过程完成后，选择**上传以获取诊断 ID**。
3. 诊断信息上传后，Docker Desktop 会打印一个诊断 ID。复制此 ID。
4. 使用您的诊断 ID 获取帮助：
   - 如果您有 Docker 订阅并已登录，请选择**联系支持**。这会打开 Docker Desktop 支持表单。填写所需信息，并将您在第三步复制的 ID 添加到**诊断 ID 字段**。然后，选择**提交**以请求 Docker Desktop 支持。
   - 如果您没有 Docker 订阅，请选择**报告错误**在 GitHub 上打开一个新的 Docker Desktop 问题。填写所需信息，并确保添加您在第三步复制的诊断 ID。

### 从错误消息诊断

1. 当出现错误消息时，选择**收集诊断信息**。收集诊断信息可能需要几分钟。在收集诊断信息时不要关闭 Docker Desktop。
2. 诊断信息上传后，Docker Desktop 会打印一个诊断 ID。复制此 ID。
3. 使用您的诊断 ID 获取帮助：
   - 如果您有 Docker 订阅并已登录，请选择**联系支持**。这会打开 Docker Desktop 支持表单。填写所需信息，并将您在第三步复制的 ID 添加到**诊断 ID 字段**。然后，选择**提交**以请求 Docker Desktop 支持。
   - 如果您没有 Docker 订阅，您可以在 [GitHub 上打开一个新的 Docker Desktop 问题](https://github.com/docker/desktop-feedback)。填写所需信息，并确保添加第二步打印的诊断 ID。

### 从终端诊断

在某些情况下，自己运行诊断很有用，例如，如果 Docker Desktop 仪表板无法启动。

运行 [`docker desktop diagnose`](/desktop/features/desktop-cli) 命令以创建并上传诊断信息：

```console
$ docker desktop diagnose --upload
```

收集诊断信息可能需要几分钟。在关闭终端之前等待进程完成。

诊断完成后，终端会显示您的诊断 ID 和诊断文件的路径。诊断 ID 由您的用户 ID 和时间戳组成。例如 `BE9AFAAF-F68B-41D0-9D12-84760E6B8740/20190905152051`。

或者，您可以使用 `com.docker.diagnose` 工具：

<Tabs :tabs="[{label:'Windows',value:'Windows'},{label:'Mac',value:'Mac'},{label:'Linux',value:'Linux'}]" group-id="os">

<TabItem value="Windows">

1. 找到 `com.docker.diagnose` 工具：

   ```console
   # 对于所有用户安装
   $ C:\Program Files\Docker\Docker\resources\com.docker.diagnose.exe

   # 对于每用户安装
   $ %LOCALAPPDATA%\Programs\DockerDesktop\resources\com.docker.diagnose.exe
   ```

2. 创建并上传诊断 ID。在 PowerShell 中运行：

   ```console
   # 对于所有用户安装
   $ & "C:\Program Files\Docker\Docker\resources\com.docker.diagnose.exe" gather -upload

   # 对于每用户安装
   $ & %LOCALAPPDATA%\Programs\DockerDesktop\resources\com.docker.diagnose.exe" gather -upload
   ```

诊断完成后，终端会显示您的诊断 ID 和诊断文件的路径。诊断 ID 由您的用户 ID 和时间戳组成。例如 `BE9AFAAF-F68B-41D0-9D12-84760E6B8740/20190905152051`。

</TabItem>

<TabItem value="Mac">

1. 找到 `com.docker.diagnose` 工具：

   ```console
   $ /Applications/Docker.app/Contents/MacOS/com.docker.diagnose
   ```

2. 创建并上传诊断 ID。运行：

   ```console
   $ /Applications/Docker.app/Contents/MacOS/com.docker.diagnose gather -upload
   ```

诊断完成后，终端会显示您的诊断 ID 和诊断文件的路径。诊断 ID 由您的用户 ID 和时间戳组成。例如 `BE9AFAAF-F68B-41D0-9D12-84760E6B8740/20190905152051`。

</TabItem>

<TabItem value="Linux">

1. 找到 `com.docker.diagnose` 工具：

   ```console
   $ /opt/docker-desktop/bin/com.docker.diagnose
   ```

2. 创建并上传诊断 ID。运行：

   ```console
   $ /opt/docker-desktop/bin/com.docker.diagnose gather -upload
   ```

诊断完成后，终端会显示您的诊断 ID 和诊断文件的路径。诊断 ID 由您的用户 ID 和时间戳组成。例如 `BE9AFAAF-F68B-41D0-9D12-84760E6B8740/20190905152051`。

</TabItem>

</Tabs>

要查看诊断文件的内容：

<Tabs :tabs="[{label:'Windows',value:'Windows'},{label:'Mac',value:'Mac'},{label:'Linux',value:'Linux'}]" group-id="os">

<TabItem value="Windows">

1. 解压文件。在 PowerShell 中，将诊断文件的路径复制并粘贴到以下命令中，然后运行它。它应该类似于以下示例：

   ```powershell
   $ Expand-Archive -LiteralPath "C:\Users\testUser\AppData\Local\Temp\5DE9978A-3848-429E-8776-950FC869186F\20230607101602.zip" -DestinationPath "C:\Users\testuser\AppData\Local\Temp\5DE9978A-3848-429E-8776-950FC869186F\20230607101602"
   ```

2. 在您首选的文本编辑器中打开文件。运行：

   ```powershell
   $ code <path-to-file>
   ```

</TabItem>

<TabItem value="Mac">

运行：

```console
$ open /tmp/<your-diagnostics-ID>.zip
```

</TabItem>

<TabItem value="Linux">

运行：

```console
$ unzip –l /tmp/<your-diagnostics-ID>.zip
```

</TabItem>

</Tabs>

#### 使用您的诊断 ID 获取帮助

如果您有 Docker 订阅，请[联系支持](https://app.docker.com/support/contact)。填写所需信息并添加您的诊断 ID。

如果您没有 Docker 订阅，请在 [GitHub](https://github.com/docker/desktop-feedback) 上创建问题。

## 检查日志

除了使用诊断选项提交日志外，您还可以自己浏览日志。

要访问 Docker Desktop 日志，请运行：

```console
$ docker desktop diagnose
```

## 查看 Docker 守护进程日志

请参阅[读取守护进程日志](/engine/daemon/logs)部分，了解如何查看 Docker 守护进程日志。

## 更多资源

- 查看特定的[故障排除主题](/desktop/troubleshoot-and-support/troubleshoot/topics)。
- [获取 Docker 产品支持](/support/)
