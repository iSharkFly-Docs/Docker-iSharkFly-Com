---
title: 从 Compose 文件使用 Bake 构建
description: 使用 Bake 构建你的 Compose 服务
---

# 从 Compose 文件使用 Bake 构建

Bake 支持 [Compose 文件格式](/reference/compose-file/)来解析 Compose 文件，并将每个服务转换为一个[目标](/build/bake/reference#target)。

```yaml
# compose.yaml
services:
  webapp-dev:
    build: &build-dev
      dockerfile: Dockerfile.webapp
      tags:
        - docker.io/username/webapp:latest
      cache_from:
        - docker.io/username/webapp:cache
      cache_to:
        - docker.io/username/webapp:cache

  webapp-release:
    build:
      <<: *build-dev
      x-bake:
        platforms:
          - linux/amd64
          - linux/arm64

  db:
    image: docker.io/username/db
    build:
      dockerfile: Dockerfile.db
```

```console
$ docker buildx bake --print
```

```json
{
  "group": {
    "default": {
      "targets": ["db", "webapp-dev", "webapp-release"]
    }
  },
  "target": {
    "db": {
      "context": ".",
      "dockerfile": "Dockerfile.db",
      "tags": ["docker.io/username/db"]
    },
    "webapp-dev": {
      "context": ".",
      "dockerfile": "Dockerfile.webapp",
      "tags": ["docker.io/username/webapp:latest"],
      "cache-from": [
        {
          "ref": "docker.io/username/webapp:cache",
          "type": "registry"
        }
      ],
      "cache-to": [
        {
          "ref": "docker.io/username/webapp:cache",
          "type": "registry"
        }
      ]
    },
    "webapp-release": {
      "context": ".",
      "dockerfile": "Dockerfile.webapp",
      "tags": ["docker.io/username/webapp:latest"],
      "cache-from": [
        {
          "ref": "docker.io/username/webapp:cache",
          "type": "registry"
        }
      ],
      "cache-to": [
        {
          "ref": "docker.io/username/webapp:cache",
          "type": "registry"
        }
      ],
      "platforms": ["linux/amd64", "linux/arm64"]
    }
  }
}
```

与 HCL 格式相比，Compose 格式有一些限制：

- 不支持指定变量或全局范围属性
- 不支持 `inherits` 服务字段，但你可以使用 [YAML 锚点](/reference/compose-file/fragments)来引用其他服务，如前面示例中的 `&build-dev` 所示。

## 使用 HCL 扩展 Compose 构建

你可以在 Compose 中保留开发设置，并在 `docker-bake.hcl` 中分层添加发布构建设置。当发布构建需要与本地开发构建不同的阶段或平台时，这很有用。Compose 也可以构建发布镜像；分离设置是一种工作流程选择。

例如，此 Compose 文件构建一个应用程序和一个用于填充开发数据的实用程序服务：

```yaml [compose.yaml]
services:
  app:
    image: docker.io/username/app:latest
    build:
      context: ./app
      target: dev
  seed:
    build:
      context: ./seed
```

在 `compose.yaml` 旁边创建 `docker-bake.hcl`：

```hcl [docker-bake.hcl]
group "default" {
  targets = ["app"]
}

target "_release" {
  platforms = ["linux/amd64", "linux/arm64"]
  attest = ["type=provenance,mode=max", "type=sbom"]
  annotations = ["org.opencontainers.image.authors=username"]
}

target "app" {
  inherits = ["_release"]
  target = "release"
}
```

Bake 会自动加载和合并两个文件。HCL 文件替换了 `default` 组的目标列表，因此 `docker buildx bake` 仅构建 `app`。`seed` 目标仍然可以通过 `docker buildx bake seed` 使用。有关文件优先级，请参阅[默认文件查找](/build/bake/overrides#default-file-lookup)。

`app` 目标保留了来自 Compose 的上下文和镜像标签，将 Dockerfile 阶段从 `dev` 覆盖为 `release`，并继承共享的平台、认证和注释。应用程序的 Dockerfile 必须定义两个阶段。其他发布目标可以继承相同的设置；请参阅[通用可重用目标](/build/bake/inheritance#common-reusable-targets)。

检查合并的配置或选择要检查的目标：

```console
$ docker buildx bake --print
$ docker buildx bake --print app
```

检查 `group.default.targets` 列表以查看默认运行的内容。从该组中省略 `seed` 不会从合并的配置中删除其定义。选择 `app` 会将打印的目标限制为该选择及其依赖项。

## `.env` 文件

你可以在名为 `.env` 的环境文件中声明默认环境变量。此文件将从执行命令的当前工作目录加载，并应用于使用 `-f` 传递的 Compose 定义。

```yaml
# compose.yaml
services:
  webapp:
    image: docker.io/username/webapp:${TAG:-v1.0.0}
    build:
      dockerfile: Dockerfile
```

```sh
# .env
TAG=v1.1.0
```

```console
$ docker buildx bake --print
```

```json
{
  "group": {
    "default": {
      "targets": ["webapp"]
    }
  },
  "target": {
    "webapp": {
      "context": ".",
      "dockerfile": "Dockerfile",
      "tags": ["docker.io/username/webapp:v1.1.0"]
    }
  }
}
```

> [!NOTE]
>
> 系统环境变量优先于 `.env` 文件中的环境变量。

## 使用 `x-bake` 扩展字段

在 Compose 规范中某些字段不可用的情况下，你可以在 Compose 文件中使用[特殊扩展](/reference/compose-file/extension)字段 `x-bake` 来评估额外的字段：

```yaml
# compose.yaml
services:
  addon:
    image: ct-addon:bar
    build:
      context: .
      dockerfile: ./Dockerfile
      args:
        CT_ECR: foo
        CT_TAG: bar
      x-bake:
        tags:
          - ct-addon:foo
          - ct-addon:alp
        platforms:
          - linux/amd64
          - linux/arm64
        cache-from:
          - user/app:cache
          - type=local,src=path/to/cache
        cache-to:
          - type=local,dest=path/to/cache
        pull: true

  aws:
    image: ct-fake-aws:bar
    build:
      dockerfile: ./aws.Dockerfile
      args:
        CT_ECR: foo
        CT_TAG: bar
      x-bake:
        secret:
          - id=mysecret,src=./secret
          - id=mysecret2,src=./secret2
        platforms: linux/arm64
        output: type=docker
        no-cache: true
```

```console
$ docker buildx bake --print
```

```json
{
  "group": {
    "default": {
      "targets": ["addon", "aws"]
    }
  },
  "target": {
    "addon": {
      "context": ".",
      "dockerfile": "./Dockerfile",
      "args": {
        "CT_ECR": "foo",
        "CT_TAG": "bar"
      },
      "tags": ["ct-addon:foo", "ct-addon:alp"],
      "cache-from": [
        {
          "ref": "user/app:cache",
          "type": "registry"
        },
        {
          "src": "path/to/cache",
          "type": "local"
        }
      ],
      "cache-to": [
        {
          "dest": "path/to/cache",
          "type": "local"
        }
      ],
      "platforms": ["linux/amd64", "linux/arm64"],
      "pull": true
    },
    "aws": {
      "context": ".",
      "dockerfile": "./aws.Dockerfile",
      "args": {
        "CT_ECR": "foo",
        "CT_TAG": "bar"
      },
      "tags": ["ct-fake-aws:bar"],
      "secret": [
        {
          "id": "mysecret",
          "src": "./secret"
        },
        {
          "id": "mysecret2",
          "src": "./secret2"
        }
      ],
      "platforms": ["linux/arm64"],
      "output": [
        {
          "type": "docker"
        }
      ],
      "no-cache": true
    }
  }
}
```

`x-bake` 的完整有效字段列表：

- `cache-from`
- `cache-to`
- `contexts`
- `no-cache`
- `no-cache-filter`
- `output`
- `platforms`
- `pull`
- `secret`
- `ssh`
- `tags`
