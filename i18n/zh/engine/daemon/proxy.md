---
title: 守护进程代理配置
description: 了解如何配置 Docker 守护进程使用 HTTP 代理
---

# 守护进程代理配置

<a name="httphttps-proxy"><!-- included for deep-links to old section --></a>

如果你的组织使用代理服务器连接到互联网，你可能需要配置 Docker 守护进程使用代理服务器。
守护进程使用代理服务器访问存储在 Docker Hub 和其他注册表上的镜像，
以及访问 Docker swarm 中的其他节点。

本页面描述如何为 Docker 守护进程配置代理。有关为 Docker CLI 配置代理设置的说明，
请参见[配置 Docker CLI 使用代理服务器](/engine/cli/proxy)。

> [!IMPORTANT]
> Docker Desktop 会忽略在 `daemon.json` 中指定的代理配置。
> 如果你使用 Docker Desktop，可以使用
> [Docker Desktop 设置](/desktop/settings-and-maintenance/settings#proxies)配置代理。

你可以通过两种方式配置这些设置：

- 通过配置文件或 CLI 标志[配置守护进程](#daemon-configuration)
- 在系统上设置[环境变量](#environment-variables)

直接配置守护进程优先于环境变量。

## 守护进程配置

你可以在 `daemon.json` 文件中配置守护进程的代理行为，
或使用 `dockerd` 命令的 `--http-proxy` 或 `--https-proxy` 标志的 CLI 标志。
推荐使用 `daemon.json` 进行配置。

```json
{
  "proxies": {
    "http-proxy": "http://proxy.example.com:3128",
    "https-proxy": "http://proxy.example.com:3128",
    "no-proxy": "*.test.example.com,.example.org,127.0.0.0/8"
  }
}
```

更改配置文件后，重启守护进程以使代理配置生效：

```console
$ sudo systemctl restart docker
```

## 环境变量

Docker 守护进程在其启动环境中检查以下环境变量以配置 HTTP 或 HTTPS 代理行为：

- `HTTP_PROXY`
- `http_proxy`
- `HTTPS_PROXY`
- `https_proxy`
- `NO_PROXY`
- `no_proxy`

### systemd 单元文件

如果你将 Docker 守护进程作为 systemd 服务运行，可以创建一个 systemd drop-in 文件，
为 `docker` 服务设置变量。

> **rootless 模式注意事项**
>
> 在 [rootless 模式](/engine/security/rootless/)下运行 Docker 时，
> systemd 配置文件的位置是不同的。在 rootless 模式下运行时，
> Docker 作为用户模式 systemd 服务启动，并使用存储在每个用户主目录中的文件
> `~/.config/systemd/<user>/docker.service.d/`。此外，必须在没有 `sudo` 
> 和使用 `--user` 标志的情况下执行 `systemctl`。
> 如果你在 rootless 模式下运行 Docker，请选择"Rootless 模式"选项卡。

<Tabs :tabs="[{label:'常规安装',value:'Regular install'},{label:'Rootless 模式',value:'Rootless mode'}]">

<TabItem value="Regular install">

1. 为 `docker` 服务创建一个 systemd drop-in 目录：

   ```console
   $ sudo mkdir -p /etc/systemd/system/docker.service.d
   ```

2. 创建一个名为 `/etc/systemd/system/docker.service.d/http-proxy.conf` 的文件，
   添加 `HTTP_PROXY` 环境变量：

   ```systemd
   [Service]
   Environment="HTTP_PROXY=http://proxy.example.com:3128"
   ```

   要代理 HTTPS 请求，设置 `HTTPS_PROXY` 环境变量：

   ```systemd
   [Service]
   Environment="HTTPS_PROXY=http://proxy.example.com:3128"
   ```

   可以设置多个环境变量；要同时设置 HTTP 和 HTTPS 代理：

   ```systemd
   [Service]
   Environment="HTTP_PROXY=http://proxy.example.com:3128"
   Environment="HTTPS_PROXY=http://proxy.example.com:3128"
   ```

   > [!NOTE]
   >
   > 代理值中的特殊字符，如 `#?!()[]{}` 必须使用 `%%` 进行双重转义。例如：
   >
   > ```systemd
   > [Service]
   > Environment="HTTP_PROXY=http://domain%%5Cuser:complex%%23pass@proxy.example.com:3128/"
   > ```

3. 如果你有需要在不代理的情况下联系的内部 Docker 注册表，
   可以通过 `NO_PROXY` 环境变量指定它们。

   `NO_PROXY` 变量指定一个包含应从代理中排除的主机的逗号分隔值的字符串。
   这些是你可以指定以排除主机的选项：
   - IP 地址前缀（`1.2.3.4`）
   - 域名或特殊 DNS 标签（`*`）
   - 域名匹配该名称和所有子域。带有前导"."的域名仅匹配子域。
     例如，给定域 `foo.example.com` 和 `example.com`：
     - `example.com` 匹配 `example.com` 和 `foo.example.com`，以及
     - `.example.com` 仅匹配 `foo.example.com`
   - 单个星号（`*`）表示不应进行代理
   - IP 地址前缀（`1.2.3.4:80`）和域名（`foo.example.com:80`）接受文字端口号

   示例：

   ```systemd
   [Service]
   Environment="HTTP_PROXY=http://proxy.example.com:3128"
   Environment="HTTPS_PROXY=http://proxy.example.com:3128"
   Environment="NO_PROXY=localhost,127.0.0.1,docker-registry.example.com,.corp"
   ```

4. 刷新更改并重启 Docker

   ```console
   $ sudo systemctl daemon-reload
   $ sudo systemctl restart docker
   ```

5. 验证配置已加载并与你所做的更改匹配，例如：

   ```console
   $ sudo systemctl show --property=Environment docker

   Environment=HTTP_PROXY=http://proxy.example.com:3128 HTTPS_PROXY=http://proxy.example.com:3128 NO_PROXY=localhost,127.0.0.1,docker-registry.example.com,.corp
   ```

</TabItem>

<TabItem value="Rootless mode">

1. 为 `docker` 服务创建一个 systemd drop-in 目录：

   ```console
   $ mkdir -p ~/.config/systemd/user/docker.service.d
   ```

2. 创建一个名为 `~/.config/systemd/user/docker.service.d/http-proxy.conf` 的文件，
   添加 `HTTP_PROXY` 环境变量：

   ```systemd
   [Service]
   Environment="HTTP_PROXY=http://proxy.example.com:3128"
   ```

   要代理 HTTPS 请求，设置 `HTTPS_PROXY` 环境变量：

   ```systemd
   [Service]
   Environment="HTTPS_PROXY=http://proxy.example.com:3128"
   ```

   可以设置多个环境变量；要同时设置 HTTP 和 HTTPS 代理：

   ```systemd
   [Service]
   Environment="HTTP_PROXY=http://proxy.example.com:3128"
   Environment="HTTPS_PROXY=http://proxy.example.com:3128"
   ```

   > [!NOTE]
   >
   > 代理值中的特殊字符，如 `#?!()[]{}` 必须使用 `%%` 进行双重转义。例如：
   >
   > ```systemd
   > [Service]
   > Environment="HTTP_PROXY=http://domain%%5Cuser:complex%%23pass@proxy.example.com:3128/"
   > ```

3. 如果你有需要在不代理的情况下联系的内部 Docker 注册表，
   可以通过 `NO_PROXY` 环境变量指定它们。

   `NO_PROXY` 变量指定一个包含应从代理中排除的主机的逗号分隔值的字符串。
   这些是你可以指定以排除主机的选项：
   - IP 地址前缀（`1.2.3.4`）
   - 域名或特殊 DNS 标签（`*`）
   - 域名匹配该名称和所有子域。带有前导"."的域名仅匹配子域。
     例如，给定域 `foo.example.com` 和 `example.com`：
     - `example.com` 匹配 `example.com` 和 `foo.example.com`，以及
     - `.example.com` 仅匹配 `foo.example.com`
   - 单个星号（`*`）表示不应进行代理
   - IP 地址前缀（`1.2.3.4:80`）和域名（`foo.example.com:80`）接受文字端口号

   示例：

   ```systemd
   [Service]
   Environment="HTTP_PROXY=http://proxy.example.com:3128"
   Environment="HTTPS_PROXY=http://proxy.example.com:3128"
   Environment="NO_PROXY=localhost,127.0.0.1,docker-registry.example.com,.corp"
   ```

4. 刷新更改并重启 Docker

   ```console
   $ systemctl --user daemon-reload
   $ systemctl --user restart docker
   ```

5. 验证配置已加载并与你所做的更改匹配，例如：

   ```console
   $ systemctl --user show --property=Environment docker

   Environment=HTTP_PROXY=http://proxy.example.com:3128 HTTPS_PROXY=http://proxy.example.com:3128 NO_PROXY=localhost,127.0.0.1,docker-registry.example.com,.corp
   ```

</TabItem>

</Tabs>
