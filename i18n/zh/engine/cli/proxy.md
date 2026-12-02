---
title: 在 Docker CLI 中使用代理服务器
description: 如何配置 Docker 客户端 CLI 使用代理服务器
---

# 在 Docker CLI 中使用代理服务器

本页介绍如何配置 Docker CLI 以通过容器中的环境变量使用代理。

本页不介绍如何为 Docker Desktop 配置代理。
有关说明，请参阅[配置 Docker Desktop 使用 HTTP/HTTPS 代理](/desktop/settings-and-maintenance/settings#proxies)。

如果您在没有 Docker Desktop 的情况下运行 Docker Engine，请参阅
[配置 Docker 守护进程使用代理](/engine/daemon/proxy)
了解如何为 Docker 守护进程（`dockerd`）本身配置代理服务器。

如果您的容器需要使用 HTTP、HTTPS 或 FTP 代理服务器，您可以通过不同的方式进行配置：

- [配置 Docker 客户端](#configure-the-docker-client)
- [使用 CLI 设置代理](#set-proxy-using-the-cli)

> [!NOTE]
>
> 遗憾的是，没有定义 Web 客户端应如何处理代理环境变量或定义它们的格式的标准。
>
> 如果您对这些变量的历史感兴趣，请查看 GitLab 团队关于此主题的博客文章：
> [We need to talk: Can we standardize NO_PROXY?](https://about.gitlab.com/blog/2021/01/27/we-need-to-talk-no-proxy/)。

## 配置 Docker 客户端

您可以使用位于 `~/.docker/config.json` 的 JSON 配置文件为 Docker 客户端添加代理配置。
构建和容器使用此文件中指定的配置。

```json
{
 "proxies": {
   "default": {
     "httpProxy": "http://proxy.example.com:3128",
     "httpsProxy": "https://proxy.example.com:3129",
     "noProxy": "*.test.example.com,.example.org,127.0.0.0/8"
   }
 }
}
```

> [!WARNING]
>
> 代理设置可能包含敏感信息。例如，某些代理服务器要求在其 URL 中包含身份验证信息，或者它们的地址可能暴露公司环境的 IP 地址或主机名。
>
> 环境变量以纯文本形式存储在容器的配置中，因此可以通过远程 API 检查或在使用 `docker commit` 时提交到镜像中。

保存文件后配置即会生效，您无需重启 Docker。但是，配置仅适用于新容器和构建，不会影响现有容器。

下表描述了可用的配置参数。

| 属性         | 描述                                                                     |
| :----------- | :----------------------------------------------------------------------- |
| `httpProxy`  | 设置 `HTTP_PROXY` 和 `http_proxy` 环境变量和构建参数。                      |
| `httpsProxy` | 设置 `HTTPS_PROXY` 和 `https_proxy` 环境变量和构建参数。                    |
| `ftpProxy`   | 设置 `FTP_PROXY` 和 `ftp_proxy` 环境变量和构建参数。                        |
| `noProxy`    | 设置 `NO_PROXY` 和 `no_proxy` 环境变量和构建参数。                          |
| `allProxy`   | 设置 `ALL_PROXY` 和 `all_proxy` 环境变量和构建参数。                        |

这些设置仅用于配置容器的代理环境变量，不用作 Docker CLI 或 Docker Engine 本身的代理设置。
有关为 CLI 和守护进程配置代理设置的信息，请参阅[环境变量](/reference/cli/docker/#environment-variables)
和[配置 Docker 守护进程使用代理服务器](/engine/daemon/proxy)部分。

### 使用代理配置运行容器

当您启动容器时，其与代理相关的环境变量将被设置为反映 `~/.docker/config.json` 中的代理配置。

例如，假设代理配置如[前面部分](#configure-the-docker-client)所示的示例，您运行的容器的环境变量设置如下：

```console
$ docker run --rm alpine sh -c 'env | grep -i  _PROXY'
https_proxy=http://proxy.example.com:3129
HTTPS_PROXY=http://proxy.example.com:3129
http_proxy=http://proxy.example.com:3128
HTTP_PROXY=http://proxy.example.com:3128
no_proxy=*.test.example.com,.example.org,127.0.0.0/8
NO_PROXY=*.test.example.com,.example.org,127.0.0.0/8
```

### 使用代理配置构建

当您调用构建时，与代理相关的构建参数会根据 Docker 客户端配置文件中的代理设置自动预填充。

假设代理配置如[前面部分](#configure-the-docker-client)所示的示例，在构建期间环境变量设置如下：

```console
$ docker build \
  --no-cache \
  --progress=plain \
  - <<EOF
FROM alpine
RUN env | grep -i _PROXY
EOF
```

```console
#5 [2/2] RUN env | grep -i _PROXY
#5 0.100 HTTPS_PROXY=https://proxy.example.com:3129
#5 0.100 no_proxy=*.test.example.com,.example.org,127.0.0.0/8
#5 0.100 NO_PROXY=*.test.example.com,.example.org,127.0.0.0/8
#5 0.100 https_proxy=https://proxy.example.com:3129
#5 0.100 http_proxy=http://proxy.example.com:3128
#5 0.100 HTTP_PROXY=http://proxy.example.com:3128
#5 DONE 0.1s
```

### 为每个守护进程配置代理设置

`~/.docker/config.json` 中 `proxies` 下的 `default` 键为客户端连接的所有守护进程配置代理设置。
要为各个守护进程配置代理，请使用守护进程的地址而不是 `default` 键。

以下示例配置了默认代理配置，以及地址为 `tcp://docker-daemon1.example.com` 的 Docker 守护进程的 no-proxy 覆盖：

```json
{
 "proxies": {
   "default": {
     "httpProxy": "http://proxy.example.com:3128",
     "httpsProxy": "https://proxy.example.com:3129",
     "noProxy": "*.test.example.com,.example.org,127.0.0.0/8"
   },
   "tcp://docker-daemon1.example.com": {
     "noProxy": "*.internal.example.net"
   }
 }
}
```

## 使用 CLI 设置代理

除了[配置 Docker 客户端](#configure-the-docker-client)之外，您还可以在调用 `docker build` 和 `docker run` 命令时在命令行上指定代理配置。

命令行上的代理配置对构建使用 `--build-arg` 标志，对运行带有代理的容器使用 `--env` 标志。

```console
$ docker build --build-arg HTTP_PROXY="http://proxy.example.com:3128" .
$ docker run --env HTTP_PROXY="http://proxy.example.com:3128" redis
```

有关可与 `docker build` 命令一起使用的所有与代理相关的构建参数的列表，请参阅
[预定义的 ARG](/reference/dockerfile#predefined-args)。
这些代理值仅在构建容器中可用。
它们不包含在构建输出中。

## 代理作为构建的环境变量

不要使用 `ENV` Dockerfile 指令为构建指定代理设置。
请改用构建参数。

使用环境变量作为代理会将配置嵌入到镜像中。
如果代理是内部代理，则从该镜像创建的容器可能无法访问它。

在镜像中嵌入代理设置也会带来安全风险，因为这些值可能包含敏感信息。
