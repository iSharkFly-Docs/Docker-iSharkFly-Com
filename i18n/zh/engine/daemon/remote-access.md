---
title: 配置 Docker 守护进程的远程访问
description: 配置远程访问允许 Docker 通过配置它在 IP 地址和端口以及 Unix 套接字上监听来接受来自远程主机的请求
---

# 配置 Docker 守护进程的远程访问

默认情况下，Docker 守护进程在 Unix 套接字上监听连接以接受来自本地客户端的请求。
你可以通过配置 Docker 在 IP 地址和端口以及 Unix 套接字上监听，
来配置它接受来自远程客户端的请求。

<!-- prettier-ignore -->
> [!WARNING]
>
> 配置 Docker 接受来自远程客户端的连接可能会使你容易受到对主机和其他攻击的未经授权访问。
>
> 至关重要的是你要了解将 Docker 开放到网络的安全影响。
> 如果不采取措施保护连接，远程非 root 用户可能会获得主机上的 root 访问权限。
>
> **不建议**在没有 TLS 的情况下进行远程访问，并且在未来的版本中需要明确选择加入。
> 有关如何使用 TLS 证书保护此连接的更多信息，请参见
> [保护 Docker 守护进程套接字](/engine/security/protect-access)。

## 启用远程访问

你可以使用 Linux 发行版的 `docker.service` systemd 单元文件来启用对守护进程的远程访问。
或者，如果你的发行版不使用 systemd，可以使用 `daemon.json` 文件。

配置 Docker 同时使用 systemd 单元文件和 `daemon.json` 文件监听连接会导致冲突，
从而阻止 Docker 启动。

### 使用 systemd 单元文件配置远程访问

1. 使用命令 `sudo systemctl edit docker.service` 在文本编辑器中打开 `docker.service` 的覆盖文件。

2. 添加或修改以下行，替换为你自己的值。

   ```systemd
   [Service]
   ExecStart=
   ExecStart=/usr/bin/dockerd -H fd:// -H tcp://127.0.0.1:2375
   ```

3. 保存文件。

4. 重新加载 `systemctl` 配置。

   ```console
   $ sudo systemctl daemon-reload
   ```

5. 重启 Docker。

   ```console
   $ sudo systemctl restart docker.service
   ```

6. 验证更改是否已生效。

   ```console
   $ sudo netstat -lntp | grep dockerd
   tcp        0      0 127.0.0.1:2375          0.0.0.0:*               LISTEN      3758/dockerd
   ```

### 使用 `daemon.json` 配置远程访问

> [!IMPORTANT]
>
> Docker Desktop for Windows 或 Docker Desktop for Mac 不支持在 `daemon.json` 中设置 `hosts`。

1. 在 `/etc/docker/daemon.json` 中设置 `hosts` 数组以连接到 Unix 套接字和 IP 地址，如下所示：

   ```json
   {
     "hosts": ["unix:///var/run/docker.sock", "tcp://127.0.0.1:2375"]
   }
   ```

2. 重启 Docker。

3. 验证更改是否已生效。

   ```console
   $ sudo netstat -lntp | grep dockerd
   tcp        0      0 127.0.0.1:2375          0.0.0.0:*               LISTEN      3758/dockerd
   ```

### 通过防火墙允许访问远程 API

如果你在运行 Docker 的同一主机上运行防火墙，并且想要从另一个远程主机访问 Docker 远程 API，
你必须配置防火墙以允许 Docker 端口上的传入连接。如果你使用 TLS 加密传输，
默认端口是 `2376`，否则是 `2375`。

两个常见的防火墙守护进程是：

- [Uncomplicated Firewall (ufw)](https://help.ubuntu.com/community/UFW)，通常用于 Ubuntu 系统。
- [firewalld](https://firewalld.org)，通常用于基于 RPM 的系统。

请查阅你的操作系统和防火墙的文档。以下信息可能有助于你入门。
本说明中使用的设置是宽松的，你可能希望使用不同的配置来更严格地锁定你的系统。

- 对于 ufw，在你的配置中设置 `DEFAULT_FORWARD_POLICY="ACCEPT"`。

- 对于 firewalld，向你的策略添加类似以下的规则。一个用于传入请求，一个用于传出请求。

  ```xml
  <direct>
    [ <rule ipv="ipv6" table="filter" chain="FORWARD_direct" priority="0"> -i zt0 -j ACCEPT </rule> ]
    [ <rule ipv="ipv6" table="filter" chain="FORWARD_direct" priority="0"> -o zt0 -j ACCEPT </rule> ]
  </direct>
  ```

  确保接口名称和链名称是正确的。

## 其他信息

有关守护进程远程访问配置选项的更详细信息，请参考
[dockerd CLI 参考](/reference/cli/dockerd#bind-docker-to-another-hostport-or-a-unix-socket)。
