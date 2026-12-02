---
title: 配置镜像仓库镜像
description: 将 Docker Hub 模板、套件和沙箱内 Docker 镜像拉取路由通过组织的镜像仓库镜像。
---

# 配置镜像仓库镜像

本页描述本地沙箱。有关云行为和限制，请参阅[比较本地和云沙箱](/ai/sandboxes/cloud/local-vs-cloud)。

镜像仓库镜像将沙箱模板和 OCI 套件的 Docker Hub 拉取路由通过您组织的镜像仓库基础设施。如果镜像满足 Docker Engine 的要求，沙箱内的 Docker 也会使用它。

## 配置镜像

将 [`platform.images.registryMirror`](/ai/sandboxes/configuration/settings#platformimagesregistrymirror) 设置为镜像主机。在需要时包含端口，但省略 URL 方案：

```console
$ sbx settings set platform.images.registryMirror registry.example.com
```

您可以为在仓库路径下存储镜像 Docker Hub 内容的镜像仓库包含路径前缀：

```console
$ sbx settings set platform.images.registryMirror registry.example.com/docker-remote
```

Docker Sandboxes 重定向解析到 Docker Hub 的镜像引用并保留其仓库路径、标签和摘要。显式命名另一个镜像仓库的引用保持不变。

如果镜像需要身份验证，请为镜像主机配置[镜像仓库凭据](/ai/sandboxes/configuration/credentials#registry-credentials)。

## 镜像沙箱内的 Docker 拉取

当设置包含没有路径前缀的非回环主机时，Docker Sandboxes 配置沙箱内的 Docker Engine 使用相同的镜像。

| 镜像设置                         | 模板和 OCI 套件拉取 | 沙箱内的 Docker 拉取 |
| -------------------------------------- | -------------------------- | ------------------------------- |
| `registry.example.com`                 | 镜像                   | 镜像                        |
| `registry.example.com:5000`            | 镜像                   | 镜像                        |
| `registry.example.com/docker-remote`   | 镜像                   | 不镜像                    |
| `localhost:5000` 或 `127.0.0.1`        | 镜像                   | 不镜像                    |

回环地址从其网络命名空间内部引用沙箱本身，因此 Docker Sandboxes 不会将它们添加到沙箱的 Docker Engine 配置中。路径前缀也被排除，因为 Docker Engine 对镜像 URL 路径的解释与镜像仓库前缀不同。

Docker Engine 通过 HTTPS 连接到镜像，因此沙箱必须信任镜像呈现的证书。对于使用内部证书颁发机构的镜像，请将 CA 添加到沙箱的系统信任存储。请参阅[组合套件后运行设置](/ai/sandboxes/customize/author/patterns#run-setup-after-combining-kits)。

模板和套件拉取立即使用更改的设置。现有沙箱保留它们创建时的 Docker Engine 镜像配置。重新创建沙箱以将更改的镜像应用于其中的 Docker。

## 禁用镜像

取消设置以禁用镜像：

```console
$ sbx settings unset platform.images.registryMirror
```

空的设置值也会禁用镜像。重新创建现有沙箱以从其 Docker Engine 配置中删除镜像。
