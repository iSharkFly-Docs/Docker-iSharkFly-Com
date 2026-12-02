---
title: 启用增强容器隔离
description: 启用增强容器隔离以保护 Docker Desktop 中的容器
---

# 启用增强容器隔离

> **订阅版本：** 商业版  
> **适用对象：** 管理员

ECI 防止恶意容器破坏 Docker Desktop，同时保持完整的开发者生产力。

本页面展示如何启用增强容器隔离（ECI）并验证其正常工作。

## 前提条件

在开始之前，您必须拥有：

- Docker 商业版订阅
- [强制登录](/desktop/enterprise/enforce-sign-in/)（仅适用于管理组织范围设置的管理员）

## 启用增强容器隔离

### 对于开发者

在 Docker Desktop 设置中启用 ECI：

1. 在 Docker Desktop 中登录您的组织。您的组织必须拥有 Docker 商业版订阅。
1. 停止并删除所有现有容器：

    ```console
    $ docker stop $(docker ps -q)
    $ docker rm $(docker ps -aq)
    ```

1. 在 Docker Desktop 中，转到 **Settings** > **General**。
1. 选择 **Use Enhanced Container Isolation** 复选框。
1. 选择 **Apply and restart**。

> [!IMPORTANT]
>
> ECI 不保护在启用该功能之前创建的容器。在启用 ECI 之前删除现有容器。

### 对于管理员

使用设置管理在组织范围内配置增强容器隔离：

<Tabs :tabs="[{label:'Docker Home',value:'Docker Home'},{label:'JSON file',value:'JSON file'}]">

<TabItem value="Docker Home">

1. 登录到 [Docker Home](https://app.docker.com) 并从左上角的账户下拉菜单中选择您的组织。
1. 选择 **Docker Desktop**，然后选择 **Settings Management**。
1. [创建或编辑设置策略](/desktop/enterprise/hardened-desktop/settings-management/configure-admin-console)。
1. 将 **Enhanced Container Isolation** 设置为 **Always enabled**。

</TabItem>

<TabItem value="JSON file">

1. 创建一个 [`admin-settings.json` 文件](/desktop/enterprise/hardened-desktop/settings-management/configure-json-file)并添加：

      ```json
      {
        "configurationFileVersion": 2,
        "enhancedContainerIsolation": {
          "value": true,
          "locked": true
        }
      }
      ```

1. 根据需要配置以下内容：
    - `"value": true`：默认启用 ECI（必需）
    - `"locked": true`：防止开发者关闭 ECI
    - `"locked": false`：允许开发者控制设置

</TabItem>

</Tabs>

### 应用配置

要使 ECI 设置生效：

- 新安装：用户启动 Docker Desktop 并登录
- 现有安装：用户必须完全退出 Docker Desktop 并重新启动

> [!IMPORTANT]
>
> 从 Docker Desktop 菜单重新启动是不够的。用户必须完全退出并重新打开 Docker Desktop。

您还可以为需要 Docker API 访问的受信任镜像配置 [Docker 套接字挂载权限](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/config)。

## 验证增强容器隔离是否激活

启用 ECI 后，使用以下方法验证其正常工作。

### 检查用户命名空间映射

运行一个容器并检查用户命名空间映射：

```console
$ docker run --rm alpine cat /proc/self/uid_map
```

启用 ECI 时：

```text
0     100000      65536
```

这显示容器的 root 用户 (0) 映射到 Docker Desktop VM 中的非特权用户 (100000)，范围为 64K 用户 ID。每个容器获得专属的用户 ID 范围以实现隔离。

关闭 ECI 时：

```text
0          0 4294967295
```

这显示容器 root 用户 (0) 直接映射到 VM root 用户 (0)，提供较少的隔离。

### 检查容器运行时

验证正在使用的容器运行时：

```console
$ docker inspect --format='{{.HostConfig.Runtime}}' <container_name>
```

启用 ECI 时，返回 `sysbox-runc`。关闭 ECI 时，返回 `runc`。

### 测试安全限制

验证 ECI 安全限制是否激活。

测试命名空间共享：

```console
$ docker run -it --rm --pid=host alpine
```

启用 ECI 时，此命令失败并显示有关 Sysbox 容器无法与宿主机共享命名空间的错误。

测试 Docker 套接字访问：

```console
$ docker run -it --rm -v /var/run/docker.sock:/var/run/docker.sock alpine
```

启用 ECI 时，除非您为受信任的镜像配置了 Docker 套接字例外，否则此命令失败。

## 用户在强制 ECI 时看到的内容

当管理员通过设置管理强制执行增强容器隔离时：

- **Use Enhanced Container Isolation** 设置在 Docker Desktop 设置中显示为启用。
- 如果设置为 `"locked": true`，则该设置被锁定并变灰。
- 所有新容器自动使用 Linux 用户命名空间。
- 现有的开发工作流继续工作而无需修改。
- 用户在 `docker inspect` 输出中看到 `sysbox-runc` 作为容器运行时。

## 下一步

- 查看[配置 Docker 套接字例外和高级设置](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/config)。
- 查看[增强容器隔离限制](/desktop/enterprise/hardened-desktop/enhanced-container-isolation/limitations)。
