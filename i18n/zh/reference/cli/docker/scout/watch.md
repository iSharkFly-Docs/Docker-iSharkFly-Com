---
title: docker scout watch
description: 监视注册表中的仓库并将镜像和索引推送到 Docker Scout
---

# docker scout watch

**描述：** 监视注册表中的仓库并将镜像和索引推送到 Docker Scout


**用法：** `docker scout watch`

## 描述

docker scout watch 命令监视注册表中的仓库并将镜像或镜像索引推送到 Docker Scout。


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all-images` |  | 推送所有镜像，而不是仅推送在 watch 命令运行期间推送的镜像 |
| `--dry-run` |  | 监视镜像并准备它们，但不推送它们 |
| `--interval` | `60` | 检查之间的间隔（秒） |
| `--org` |  | 镜像将被推送到的 Docker 组织的命名空间 |
| `--refresh-registry` |  | 在每次运行时刷新注册表的仓库列表。仅与 --registry 一起使用。 |
| `--registry` |  | 要监视的注册表 |
| `--repository` |  | 要监视的仓库 |
| `--sbom` | `true` | 创建并上传 SBOM |
| `--tag` |  | 匹配要监视的标签的正则表达式 |
| `--workers` | `3` | 并发工作进程的数量 |

## 示例

### 监视两个仓库的新镜像并推送它们

```console
$ docker scout watch --org my-org --repository registry-1.example.com/repo-1 --repository registry-2.example.com/repo-2
```

### 仅推送具有特定标签的镜像

```console
$ docker scout watch --org my-org --repository registry.example.com/my-service --tag latest
```

### 监视注册表的所有仓库

```console
$ docker scout watch --org my-org --registry registry.example.com
```

### 推送所有镜像，而不仅仅是新镜像

```console
$ docker scout watch --org my-org --repository registry.example.com/my-service --all-images
```

### 配置 Artifactory 集成

以下示例为 Artifactory 创建一个 Web 钩子端点以推送新镜像事件：

```console
$ export DOCKER_SCOUT_ARTIFACTORY_API_USER=user
$ export DOCKER_SCOUT_ARTIFACTORY_API_PASSWORD=password
$ export DOCKER_SCOUT_ARTIFACTORY_WEBHOOK_SECRET=foo

$ docker scout watch --registry "type=artifactory,registry=example.jfrog.io,api=https://example.jfrog.io/artifactory,include=*/frontend*,exclude=*/dta/*,repository=docker-local,port=9000,subdomain-mode=true" --refresh-registry
```

这将在端口 `9000` 上启动一个 HTTP 服务器，该服务器将接收所有 `component` Web
钩子事件，可选择验证 HMAC 签名。

### 配置 Harbor 集成

以下示例为 Harbor 创建一个 Web 钩子端点以推送新镜像事件：

```console
$ export DOCKER_SCOUT_HARBOR_API_USER=admin
$ export DOCKER_SCOUT_HARBOR_API_PASSWORD=password
$ export DOCKER_SCOUT_HARBOR_WEBHOOK_AUTH="token foo"

$ docker scout watch --registry 'type=harbor,registry=demo.goharbor.io,api=https://demo.goharbor.io,include=*/foo/*,exclude=*/bar/*,port=9000' --refresh-registry
```

这将在端口 `9000` 上启动一个 HTTP 服务器，该服务器将接收所有 `component` Web
钩子事件，可选择验证 HMAC 签名。

### 配置 Nexus 集成

以下示例显示如何配置 Sonartype Nexus 集成：

```console
$ export DOCKER_SCOUT_NEXUS_API_USER=admin
$ export DOCKER_SCOUT_NEXUS_API_PASSWORD=admin124

$ docker scout watch --registry 'type=nexus,registry=localhost:8082,api=http://localhost:8081,include=*/foo/*,exclude=*/bar/*,"repository=docker-test1,docker-test2"' --refresh-registry
```

这将摄取 Nexus 仓库中名为 `docker-test1`
和 `docker-test2` 的所有镜像和标签，这些镜像和标签与 `*/foo/*` 包含和 `*/bar/*` 排除的 glob
模式匹配。

您还可以为 Nexus 创建一个 Web 钩子端点以推送新镜像事件：

```console
$ export DOCKER_SCOUT_NEXUS_API_USER=admin
$ export DOCKER_SCOUT_NEXUS_API_PASSWORD=admin124
$ export DOCKER_SCOUT_NEXUS_WEBHOOK_SECRET=mysecret

$ docker scout watch --registry 'type=nexus,registry=localhost:8082,api=http://localhost:8081,include=*/foo/*,exclude=*/bar/*,"repository=docker-test1,docker-test2",port=9000' --refresh-registry
```

这将在端口 `9000` 上启动一个 HTTP 服务器，该服务器将接收所有 `component` Web
钩子事件，可选择验证 HMAC 签名。

### 为其他 OCI 注册表配置集成

以下示例显示如何集成实现
`_catalog` 端点的 OCI 注册表：

```console
$ docker scout watch --registry 'type=oci,registry=registry.example.com,include=*/scout-artifact-registry/*'
```
