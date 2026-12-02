---
title: 使用插值在 Compose 文件中设置、使用和管理变量
description: 如何使用插值在 Compose 文件中设置、使用和管理变量
---

# 使用插值在 Compose 文件中设置、使用和管理变量

Compose 文件可以使用变量来提供更大的灵活性。如果您想快速切换镜像标签以测试多个版本，或者想根据本地环境调整卷源，您不需要每次都编辑 Compose 文件，只需设置在运行时向 Compose 文件中插入值的变量即可。

插值还可以用于在运行时向 Compose 文件中插入值，然后用于将变量传递到容器的环境中。

下面是一个简单的示例：

```console
$ cat .env
TAG=v1.5
$ cat compose.yaml
services:
  web:
    image: "webapp:${TAG}"
```

当您运行 `docker compose up` 时，Compose 文件中定义的 `web` 服务会[插值](/compose/how-tos/environment-variables/variable-interpolation)在 `.env` 文件中设置的镜像 `webapp:v1.5`。您可以使用 [config 命令](/reference/cli/docker/compose/config)验证这一点，该命令将解析后的应用程序配置打印到终端：

```console
$ docker compose config
services:
  web:
    image: 'webapp:v1.5'
```

## 插值语法

插值适用于不带引号和双引号的值。
支持大括号 (`${VAR}`) 和非大括号 (`$VAR`) 表达式。

对于大括号表达式，支持以下格式：
- 直接替换
  - `${VAR}` -> `VAR` 的值
- 默认值
  - `${VAR:-default}` -> 如果 `VAR` 已设置且非空，则为 `VAR` 的值，否则为 `default`
  - `${VAR-default}` -> 如果 `VAR` 已设置，则为 `VAR` 的值，否则为 `default`
- 必需值
  - `${VAR:?error}` -> 如果 `VAR` 已设置且非空，则为 `VAR` 的值，否则退出并显示错误
  - `${VAR?error}` -> 如果 `VAR` 已设置，则为 `VAR` 的值，否则退出并显示错误
- 替代值
  - `${VAR:+replacement}` -> 如果 `VAR` 已设置且非空，则为 `replacement`，否则为空
  - `${VAR+replacement}` -> 如果 `VAR` 已设置，则为 `replacement`，否则为空

有关更多信息，请参阅 Compose 规范中的[插值](/reference/compose-file/interpolation)。

## 使用插值设置变量的方法

Docker Compose 可以从多个源将变量插值到 Compose 文件中。

请注意，当多个源声明同一变量时，优先级适用：

1. 来自 shell 环境的变量
2. 来自使用 `--env-file` 设置的文件的变量
3. 如果未设置 `--env-file`，则来自项目目录中 `.env` 文件的变量，
   其中项目目录为：
   - 如果设置了 `--project-directory`
   - 否则，使用 `-f`/`--file` 指定的第一个 Compose 文件的目录
   - 否则，您的 shell 的当前目录 (`PWD`)

您可以通过运行 `docker compose config --environment` 来检查 Compose 用于插值 Compose 模型的变量和值。

### `.env` 文件

Docker Compose 中的 `.env` 文件是一个文本文件，用于定义在运行 `docker compose up` 时应可用于插值的变量。此文件通常包含变量的键值对，它允许您在一个地方集中管理配置。如果您需要存储多个变量，`.env` 文件很有用。

`.env` 文件是设置变量的默认方法。`.env` 文件应放在项目目录的根目录中，紧挨着您的 `compose.yaml` 文件。有关格式化环境文件的更多信息，请参阅[环境文件语法](#env-file-syntax)。

基本示例：

```console
$ cat .env
## 基于 DEV_MODE 定义 COMPOSE_DEBUG，默认为 false
COMPOSE_DEBUG=${DEV_MODE:-false}

$ cat compose.yaml 
  services:
    webapp:
      image: my-webapp-image
      environment:
        - DEBUG=${COMPOSE_DEBUG}

$ DEV_MODE=true docker compose config
services:
  webapp:
    environment:
      DEBUG: "true"
```

#### 附加信息 

- 如果您在 `.env` 文件中定义了一个变量，可以使用 [`environment` 属性](/reference/compose-file/container-spec#environment)在 `compose.yaml` 中直接引用它。例如，如果您的 `.env` 文件包含环境变量 `DEBUG=1`，并且您的 `compose.yaml` 文件如下所示：
   ```yaml
    services:
      webapp:
        image: my-webapp-image
        environment:
          - DEBUG=${DEBUG}
   ```
   Docker Compose 用 `.env` 文件中的值替换 `${DEBUG}`

   > [!IMPORTANT]
   >
   > 在 `.env` 文件中使用也用作容器环境中的环境变量的变量时，请注意[环境变量优先级](/compose/how-tos/environment-variables/envvars-precedence)。

- 您可以将 `.env` 文件放在项目根目录以外的位置，然后使用 CLI 中的 [`--env-file` 选项](#substitute-with---env-file)，以便 Compose 可以导航到它。

- 如果使用 [`--env-file` 替换](#substitute-with---env-file)，您的 `.env` 文件可以被另一个 `.env` 覆盖。

> [!IMPORTANT]
>
> 从 `.env` 文件进行替换是 Docker Compose CLI 功能。
>
> 运行 `docker stack deploy` 时，Swarm 不支持此功能。

#### `.env` 文件语法

以下语法规则适用于环境文件：

- 以 `#` 开头的行作为注释处理并被忽略。
- 空白行被忽略。
- 不带引号和双引号 (`"`) 的值应用插值。
- 每一行代表一个键值对。值可以选择加引号。
- 分隔键和值的分隔符可以是 `=` 或 `:`。
- 值前后的空格被忽略。
  - `VAR=VAL` -> `VAL`
  - `VAR="VAL"` -> `VAL`
  - `VAR='VAL'` -> `VAL`
  - `VAR: VAL` -> `VAL`
  - `VAR = VAL  ` -> `VAL` <!-- markdownlint-disable-line no-space-in-code -->
- 不带引号的值的内联注释必须以空格开头。
  - `VAR=VAL # comment` -> `VAL`
  - `VAR=VAL# not a comment` -> `VAL# not a comment`
- 带引号的值的内联注释必须跟在结束引号后面。
  - `VAR="VAL # not a comment"` -> `VAL # not a comment`
  - `VAR="VAL" # comment` -> `VAL`
- 单引号 (`'`) 值按字面使用。
  - `VAR='$OTHER'` -> `$OTHER`
  - `VAR='${OTHER}'` -> `${OTHER}`
- 引号可以用 `\` 转义。
  - `VAR='Let\'s go!'` -> `Let's go!`
  - `VAR="{\"hello\": \"json\"}"` -> `{"hello": "json"}`
- 在双引号值中支持常见的 shell 转义序列，包括 `\n`、`\r`、`\t` 和 `\\`。
  - `VAR="some\tvalue"` -> `some  value`
  - `VAR='some\tvalue'` -> `some\tvalue`
  - `VAR=some\tvalue` -> `some\tvalue`
- 单引号值可以跨多行。示例：

   ```yaml
   KEY='SOME
   VALUE'
   ```

   如果您然后运行 `docker compose config`，您将看到：
  
   ```yaml
   environment:
     KEY: |-
       SOME
       VALUE
   ```

### 使用 `--env-file` 替换

您可以在 `.env` 文件中为多个环境变量设置默认值，然后将该文件作为参数传递给 CLI。

此方法的优势在于您可以将文件存储在任何位置并适当命名，例如，
此文件路径相对于执行 Docker Compose 命令的当前工作目录。使用 `--env-file` 选项传递文件路径：

```console
$ docker compose --env-file ./config/.env.dev up
```

#### 附加信息 

- 如果您想临时覆盖 `compose.yaml` 文件中已引用的 `.env` 文件，此方法很有用。例如，您可能有不同的 `.env` 文件用于生产 (`.env.prod`) 和测试 (`.env.test`)。
  在以下示例中，有两个环境文件，`.env` 和 `.env.dev`。两者为 `TAG` 设置了不同的值。
  ```console
  $ cat .env
  TAG=v1.5
  $ cat ./config/.env.dev
  TAG=v1.6
  $ cat compose.yaml
  services:
    web:
      image: "webapp:${TAG}"
  ```
  如果命令行中未使用 `--env-file`，则默认加载 `.env` 文件：
  ```console
  $ docker compose config
  services:
    web:
      image: 'webapp:v1.5'
  ```
  传递 `--env-file` 参数会覆盖默认文件路径：
  ```console
  $ docker compose --env-file ./config/.env.dev config
  services:
    web:
      image: 'webapp:v1.6'
  ```
  当传递无效的文件路径作为 `--env-file` 参数时，Compose 返回错误：
  ```console
  $ docker compose --env-file ./doesnotexist/.env.dev  config
  ERROR: Couldn't find env file: /home/user/./doesnotexist/.env.dev
  ```
- 您可以使用多个 `--env-file` 选项来指定多个环境文件，Docker Compose 会按顺序读取它们。后面的文件可以覆盖前面文件中的变量。
  ```console
  $ docker compose --env-file .env --env-file .env.override up
  ```
- 您可以在启动容器时从命令行覆盖特定的环境变量。
  ```console
  $ docker compose --env-file .env.dev up -e DATABASE_URL=mysql://new_user:new_password@new_db:3306/new_database
  ```

### 本地 `.env` 文件与 &lt;项目目录&gt; `.env` 文件

`.env` 文件还可用于声明用于控制 Compose 行为和要加载的文件的[预定义环境变量](/compose/how-tos/environment-variables/envvars)。

在没有显式 `--env-file` 标志的情况下执行时，Compose 会在项目目录中搜索 `.env` 文件，并加载值以进行自配置和插值。
项目目录由 `--project-directory` 确定（如果已设置），否则由使用 `-f`/`--file` 指定的第一个 Compose 文件的目录确定，否则为 `PWD`。
如果此文件中的值定义了 `COMPOSE_FILE` 预定义变量，这会导致项目目录设置为另一个文件夹，Compose 会加载第二个 `.env` 文件（如果存在）。此第二个 `.env` 文件的优先级较低。

这种机制使得可以使用自定义变量集作为覆盖来调用现有的 Compose 项目，而无需通过命令行传递环境变量。

```console
$ cat .env
COMPOSE_FILE=../compose.yaml
POSTGRES_VERSION=9.3

$ cat ../compose.yaml 
services:
  db:
    image: "postgres:${POSTGRES_VERSION}"
$ cat ../.env
POSTGRES_VERSION=9.2

$ docker compose config
services:
  db:
    image: "postgres:9.3"
```

### 从 shell 替换

您可以使用来自主机的现有环境变量或执行 `docker compose` 命令的 shell 环境。这允许您在运行时动态地将值注入 Docker Compose 配置中。
例如，假设 shell 包含 `POSTGRES_VERSION=9.3`，并且您提供以下配置：

```yaml
db:
  image: "postgres:${POSTGRES_VERSION}"
```

当您使用此配置运行 `docker compose up` 时，Compose 会在 shell 中查找 `POSTGRES_VERSION` 环境变量并替换其值。对于此示例，Compose 在运行配置之前将镜像解析为 `postgres:9.3`。

如果未设置环境变量，Compose 会用空字符串替换。在前面的示例中，如果未设置 `POSTGRES_VERSION`，则 image 选项的值为 `postgres:`。

> [!NOTE]
>
> `postgres:` 不是有效的镜像引用。Docker 期望不带标签的引用，如 `postgres`（默认为最新镜像），或带标签的引用，如 `postgres:15`。
