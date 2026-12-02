---
title: 覆盖配置
description: 了解如何覆盖 Bake 文件中的配置以使用不同的属性进行构建。
---

# 覆盖配置

Bake 支持从文件加载构建定义，但有时你需要更大的灵活性来配置这些定义。例如，你可能希望在特定环境中构建时或针对特定目标覆盖某个属性。

要覆盖目标属性或用于配置它们的变量，请使用：

- [文件覆盖](#文件覆盖)
- [CLI 覆盖](#命令行)
- [变量覆盖](#变量)
- [环境变量覆盖](#环境变量)

## 文件覆盖

你可以加载多个定义目标构建配置的 Bake 文件。当你想要将配置分离到不同的文件中以获得更好的组织，或者根据加载的文件条件性地覆盖配置时，这很有用。

### 默认文件查找

你可以使用 `--file` 或 `-f` 标志来指定要加载的文件。如果你没有指定任何文件，Bake 将使用以下查找顺序：

1. `compose.yaml`
2. `compose.yml`
3. `docker-compose.yml`
4. `docker-compose.yaml`
5. `docker-bake.json`
6. `docker-bake.hcl`
7. `docker-bake.override.json`
8. `docker-bake.override.hcl`

如果找到多个 Bake 文件，所有文件都会被加载并合并为单个定义。文件按照查找顺序合并。

```console
$ docker buildx bake --print
[+] Building 0.0s (1/1) FINISHED                                                                                                                                                                                            
 => [internal] load local bake definitions                                                                                                                                                                             0.0s
 => => reading compose.yaml 45B / 45B                                                                                                                                                                                  0.0s
 => => reading docker-bake.hcl 113B / 113B                                                                                                                                                                             0.0s
 => => reading docker-bake.override.hcl 65B / 65B
```

如果合并的文件包含重复的属性定义，这些定义会根据属性类型被合并或被最后出现的定义覆盖。

Bake 将尝试按找到的顺序加载所有文件。如果多个文件定义了同一目标，属性会被合并或覆盖。在覆盖的情况下，最后加载的优先。

例如，给定以下文件：

```hcl [docker-bake.hcl]
variable "TAG" {
  default = "foo"
}

target "default" {
  tags = ["username/my-app:${TAG}"]
}
```

```hcl [docker-bake.override.hcl]
variable "TAG" {
  default = "bar"
}
```

由于 `docker-bake.override.hcl` 在默认查找顺序中最后加载，`TAG` 变量被覆盖为值 `bar`。

```console
$ docker buildx bake --print
{
  "target": {
    "default": {
      "context": ".",
      "dockerfile": "Dockerfile",
      "tags": ["username/my-app:bar"]
    }
  }
}
```

### 手动文件覆盖

你可以使用 `--file` 标志显式指定要加载的文件，并以此作为条件性应用覆盖文件的方式。

例如，你可以创建一个为特定环境定义一组配置的文件，并仅在为该环境构建时加载它。以下示例展示了如何加载将 `TAG` 变量设置为 `bar` 的 `override.hcl` 文件。然后 `TAG` 变量在 `default` 目标中使用。

```hcl [docker-bake.hcl]
variable "TAG" {
  default = "foo"
}

target "default" {
  tags = ["username/my-app:${TAG}"]
}
```

```hcl [overrides.hcl]
variable "TAG" {
  default = "bar"
}
```

不使用 `--file` 标志打印构建配置显示 `TAG` 变量设置为默认值 `foo`。

```console
$ docker buildx bake --print
{
  "target": {
    "default": {
      "context": ".",
      "dockerfile": "Dockerfile",
      "tags": [
        "username/my-app:foo"
      ]
    }
  }
}
```

使用 `--file` 标志加载 `overrides.hcl` 文件会将 `TAG` 变量覆盖为值 `bar`。

```console
$ docker buildx bake -f docker-bake.hcl -f overrides.hcl --print
{
  "target": {
    "default": {
      "context": ".",
      "dockerfile": "Dockerfile",
      "tags": [
        "username/my-app:bar"
      ]
    }
  }
}
```

## 命令行

你还可以使用 [`--set` 标志](/reference/cli/docker/buildx/bake#set)从命令行覆盖目标配置：

```hcl
# docker-bake.hcl
target "app" {
  args = {
    mybuildarg = "foo"
  }
}
```

```console
$ docker buildx bake --set app.arg.mybuildarg=bar \
    --set app.platform=linux/arm64 app --print
```

```json
{
  "group": {
    "default": {
      "targets": ["app"]
    }
  },
  "target": {
    "app": {
      "context": ".",
      "dockerfile": "Dockerfile",
      "args": {
        "mybuildarg": "bar"
      },
      "platforms": ["linux/arm64"]
    }
  }
}
```

> [!NOTE]
>
> `--set` 是一个可重复的标志。对于数组字段如 `tag`，重复 `--set` 以提供多个值或使用 `+=` 追加而不替换。空赋值，如 `--set app.tag=`，会清空数组。后续赋值会向清空的数组添加值。不支持数组字面量语法如 `--set app.tag=[a,b]`。

覆盖键使用单数名称，如 `arg`、`secret` 和 `tag`。这些名称适用于 `--set` 选择器；Bake 文件属性保留其现有名称，如 `args` 和 `tags`。旧的复数覆盖拼写仍作为别名支持。

`context` 和 `contexts` 不是别名：`context` 设置主构建上下文，而 `contexts.<name>` 设置一个命名上下文。别名 `secrets` 仅适用于密钥列表覆盖；`secrets.<id>` 无效。

你可以使用模式匹配多个目标。引用覆盖以防止你的 shell 在 Bake 读取之前展开模式：

```console
$ docker buildx bake --set 'foo*.arg.mybuildarg=value'
$ docker buildx bake --set '*.platform=linux/arm64'
$ docker buildx bake --set 'foo*.no-cache'
```

第一和第三个命令影响名称以 `foo` 开头的目标。第二个为所有目标设置平台。有关覆盖键、别名、模式语法和支持 `+=` 的字段的完整列表，请参阅 [`--set` 参考](/reference/cli/docker/buildx/bake#set)。

### 覆盖列表属性

诸如 `secret`、`ssh` 和 `output` 等属性可以在 Bake 文件中使用对象列表。在 `--set` 值中，使用相应构建标志的内联语法，而不是 HCL 对象或数组。例如，`secret` 使用与 [`build --secret`](/reference/cli/docker/buildx/build#secret) 相同的 `id=...,src=...` 语法。

使用 `=` 替换密钥列表，`+=` 添加密钥，或空值清空列表：

```console
$ docker buildx bake --set app.secret=id=aws,src=./credentials app
$ docker buildx bake --set app.secret+=id=gcp,env=GCP_CREDENTIALS app
$ docker buildx bake --set app.secret= app
```

这些操作影响整个列表。要仅更改一个已声明密钥的源而保留其他密钥，请使用 `secret.<id>`。

### 覆盖密钥源

使用 `--set <target>.secret.<id>=<source>` 更改现有密钥的源而不替换目标的密钥列表。密钥 ID 必须已由目标声明。

例如，在 Bake 文件中声明一个 `aws` 密钥：

```hcl [docker-bake.hcl]
target "app" {
  secret = [{
    id  = "aws"
    src = "./credentials"
  }]
}
```

从环境变量或不同文件提供其值：

```console
$ docker buildx bake --set app.secret.aws=env=AWS_CREDENTIALS app
$ docker buildx bake --set app.secret.aws=src=/path/to/credentials app
```

构建仍然以 `aws` 接收密钥。其他已声明的密钥保留其源。如果目标没有声明 `aws`，或覆盖值中的 `id=` 命名了不同的密钥，覆盖将失败。此形式不支持 `+=`。

命名源覆盖在密钥列表覆盖之后应用，因此 ID 必须存在于结果列表中。该值使用 `env=...` 或 `src=...` 描述完整的源；它不涉及对象字段如 `secret.aws.env`。

### 覆盖资源限制

使用 `--set <target>.resource.<name>=<value>` 更改运行构建步骤的容器的资源限制。例如，覆盖 `app` 目标的内存和 CPU 限制：

```console
$ docker buildx bake --set app.resource.memory=2g \
    --set app.resource.cpu-quota=50000 app
```

支持的名称有 `memory`、`memory-swap`、`cpu-shares`、`cpu-period`、`cpu-quota`、`cpuset-cpus` 和 `cpuset-mems`。每个覆盖仅更改命名的限制，保留 Bake 定义中的其他限制。资源覆盖不支持 `+=`。

这些限制需要支持每步资源限制的 BuildKit 守护进程，并在 Linux 上生效。它们控制构建步骤内的资源，而不是同时运行多少个 Bake 目标。有关单位和支持的值，请参阅 [`--resource` 参考](/reference/cli/docker/buildx/build#resource)，有关文件配置，请参阅 [`resources` 属性](/build/bake/reference#targetresources)。

## 变量

使用 `--var NAME=value` 为单次调用覆盖已声明的 Bake 变量。例如，设置 `TAG` 而不在 shell 中导出它：

```console
$ docker buildx bake --var TAG=dev webapp
```

该值优先于同名的环境变量。与 `--set webapp.tags=...` 不同，这会更改 Bake 定义中使用该变量的所有地方。有关优先级、类型和重复标志，请参阅[覆盖变量值](/build/bake/variables#override-variable-values)。

## 环境变量

你还可以使用环境变量覆盖配置。

Bake 允许你使用环境变量覆盖 `variable` 块的值。只有 `variable` 块可以用环境变量覆盖。这意味着你需要在 bake 文件中定义变量，然后设置同名的环境变量来覆盖它。

要禁用这些查找，设置 `BUILDX_BAKE_DISABLE_VARS_ENV_LOOKUP=1`；请参阅[变量参考](/build/building/variables#buildx_bake_disable_vars_env_lookup)。你仍然可以使用 `--var NAME=value` 显式提供变量值。

以下示例展示了如何在 Bake 文件中定义带有默认值的 `TAG` 变量，并使用环境变量覆盖它。

```hcl
variable "TAG" {
  default = "latest"
}

target "default" {
  context = "."
  dockerfile = "Dockerfile"
  tags = ["docker.io/username/webapp:${TAG}"]
}
```

```console
$ export TAG=$(git rev-parse --short HEAD)
$ docker buildx bake --print webapp
```

`TAG` 变量被环境变量的值覆盖，该值是由 `git rev-parse --short HEAD` 生成的短提交哈希。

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
      "tags": ["docker.io/username/webapp:985e9e9"]
    }
  }
}
```

### 类型强制转换

支持使用环境变量覆盖非字符串变量。作为环境变量传递的值首先被强制转换为适当的类型。

以下示例定义了一个 `PORT` 变量。`backend` 目标按原样使用 `PORT` 变量，`frontend` 目标使用 `PORT` 值加一。

```hcl
variable "PORT" {
  default = 3000
}

group "default" {
  targets = ["backend", "frontend"]
}

target "backend" {
  args = {
    PORT = PORT
  }
}

target "frontend" {
  args = {
    PORT = add(PORT, 1)
  }
}
```

使用环境变量覆盖 `PORT` 将首先将值强制转换为预期类型（整数），然后再运行 `frontend` 目标中的表达式。

```console
$ PORT=7070 docker buildx bake --print
```

```json
{
  "group": {
    "default": {
      "targets": [
        "backend",
        "frontend"
      ]
    }
  },
  "target": {
    "backend": {
      "context": ".",
      "dockerfile": "Dockerfile",
      "args": {
        "PORT": "7070"
      }
    },
    "frontend": {
      "context": ".",
      "dockerfile": "Dockerfile",
      "args": {
        "PORT": "7071"
      }
    }
  }
}
```
