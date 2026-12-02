---
title: 如何备份和恢复您的 Docker Desktop 数据
---

# 如何备份和恢复您的 Docker Desktop 数据

使用此程序备份和恢复您的镜像和容器数据。如果您想重置 VM 磁盘或将 Docker 环境移动到新计算机，或从失败的 Docker Desktop 更新或安装中恢复，这将非常有用。

> [!IMPORTANT]
>
> 如果您使用卷或绑定挂载来存储容器数据，可能不需要备份容器，但请务必记住创建容器时使用的选项，或者如果您想在重新安装后使用相同配置重新创建容器，请使用 [Docker Compose 文件](/reference/compose-file/)。

## 如果 Docker Desktop 正常运行

### 保存您的数据

1. 使用 [`docker container commit`](/reference/cli/docker/container/commit) 将您的容器提交为镜像。

   提交容器会将文件系统更改和某些容器配置(如标签和环境变量)存储为本地镜像。请注意,环境变量可能包含敏感信息,如密码或代理身份验证,因此在将生成的镜像推送到注册表时要小心。

   还要注意,附加到容器的卷中的文件系统更改不会包含在镜像中,必须单独备份。

   如果您使用[命名卷](/engine/storage/#more-details-about-mount-types)来存储容器数据(如数据库),请参阅存储部分中的[备份、恢复或迁移数据卷](/engine/storage/volumes#back-up-restore-or-migrate-data-volumes)页面。

1. 使用 [`docker push`](/reference/cli/docker/image/push) 将您在本地构建并希望保留的任何镜像推送到 [Docker Hub 注册表](/docker-hub/)。
   
   > [!TIP]
   >
   > 如果您的镜像包含敏感内容,请[将仓库可见性设置为私有](/docker-hub/repos/)。

   或者,使用 [`docker image save -o images.tar image1 [image2 ...]`](/reference/cli/docker/image/save) 将您要保留的任何镜像保存到本地 `.tar` 文件。

备份数据后,您可以卸载当前版本的 Docker Desktop 并[安装不同版本](/desktop/release-notes)或将 Docker Desktop 重置为出厂默认设置。

### 恢复您的数据

1. 加载您的镜像。

   - 如果您推送到了 Docker Hub:
   
      ```console
      $ docker pull <my-backup-image>
      ```
   
   - 如果您保存了 `.tar` 文件:
   
      ```console
      $ docker image load -i images.tar
      ```

1. 如果需要,使用 [`docker run`](/reference/cli/docker/container/run) 或 [Docker Compose](/compose/) 重新创建您的容器。

要恢复卷数据,请参阅[备份、恢复或迁移数据卷](/engine/storage/volumes#back-up-restore-or-migrate-data-volumes)。

## 如果 Docker Desktop 无法启动或您想备份整个 Docker Desktop VM

如果 Docker Desktop 无法启动且必须重新安装,您可以直接从磁盘备份其 VM 磁盘和镜像数据。备份这些文件之前,Docker Desktop 必须完全停止。

> [!NOTE]
>
> 以下路径是默认位置。如果您已自定义**磁盘镜像位置**设置(**设置** > **资源** > **高级**),请改为备份已配置位置的文件。

<Tabs :tabs="[{label:'Windows',value:'Windows'},{label:'Mac',value:'Mac'},{label:'Linux',value:'Linux'}]">

<TabItem value="Windows">

Windows 上的 Docker Desktop 根据您使用的后端将 VM 数据存储在不同的位置。检查**设置** > **常规** > **选择虚拟机管理器(VMM)**以查看哪个适用于您。

1. 备份 Docker 容器/镜像。

   对于 WSL 2,备份以下文件:

   ```console
   %LOCALAPPDATA%\Docker\wsl\disk\docker_data.vhdx
   ```

   如果您正在运行任何 WSL Linux 发行版(Ubuntu、Alpine 等),请使用 [Microsoft 指南](https://learn.microsoft.com/en-us/windows/wsl/export-import)分别备份它们。

   对于 Hyper-V,备份以下文件:

   ```console
   %ProgramData%\DockerDesktop\vm-data\DockerDesktop.vhdx
   ```

   对于 Docker VMM,备份以下文件:

   ```console
   %LOCALAPPDATA%\Docker\vm-data\DockerDesktop.vhdx
   ```

1. 将备份复制到安全位置。

1. 重新安装 Docker Desktop 后,将 `.vhdx` 文件恢复到后端的相同位置,如果需要,重新导入 WSL 发行版。

</TabItem>

<TabItem value="Mac">

1. 备份 Docker 容器/镜像。

   备份以下文件:

   ```console
   ~/Library/Containers/com.docker.docker/Data/vms/0/data/Docker.raw
   ```

   将其复制到安全位置。

   > [!TIP]
   >
   > 要在 Time Machine 备份中包含 Docker Desktop 数据,请确保 `~/Library/Containers/com.docker.docker` 目录未从您的 Time Machine 备份配置中排除。

1. 恢复。

   重新安装 Docker Desktop 后,将 `Docker.raw` 恢复到相同位置。

</TabItem>

<TabItem value="Linux">

1. 备份 Docker 容器/镜像:

   备份以下文件:

   ```console
   ~/.docker/desktop/vms/0/data/Docker.raw
   ```

   将其复制到安全位置。

1. 恢复。

   重新安装 Docker Desktop 后,将 `Docker.raw` 恢复到相同位置。

</TabItem>

</Tabs>
