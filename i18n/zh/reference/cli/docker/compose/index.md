---
title: docker compose
description: Docker Compose
---

# docker compose

**描述：** Docker Compose

**用法：** `docker compose`

## 描述

使用 Docker 定义和运行多容器应用程序

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all-resources` |  | 包含所有资源，即使是服务未使用的资源 |
| `--ansi` | `auto` | 控制何时打印 ANSI 控制字符（"never"\|"always"\|"auto"） |
| `--compatibility` |  | 在向后兼容模式下运行 compose |
| `--dry-run` |  | 在干运行模式下执行命令 |
| `--env-file` |  | 指定备用环境文件 |
| `-f`, `--file` |  | Compose 配置文件 |
| `--parallel` | `-1` | 控制最大并行度，-1 表示无限制 |
| `--profile` |  | 指定要启用的配置文件 |
| `--progress` |  | 设置进度输出类型（auto、tty、plain、json、quiet） |
| `--project-directory` |  | 指定备用工作目录<br>（默认：第一个指定的 Compose 文件的路径） |
| `-p`, `--project-name` |  | 项目名称 |

## 示例

### 使用 `-f` 指定一个或多个 Compose 文件的名称和路径
使用 `-f` 标志指定 Compose [配置文件](/reference/compose-file/)的位置。

#### 指定多个 Compose 文件
您可以提供多个 `-f` 配置文件。当您提供多个文件时，Compose 将它们组合成单个配置。Compose 按照您提供文件的顺序构建配置。后续文件会覆盖并添加到其前面的文件。

例如，考虑以下命令行：

```console
$ docker compose -f compose.yaml -f compose.admin.yaml run backup_db
```

`compose.yaml` 文件可能指定了一个 `webapp` 服务。

```yaml
services:
  webapp:
    image: examples/web
    ports:
      - "8000:8000"
    volumes:
      - "/data"
```
如果 `compose.admin.yaml` 也指定了这个相同的服务，任何匹配的字段都会覆盖前一个文件。新值将添加到 `webapp` 服务配置中。

```yaml
services:
  webapp:
    build: .
    environment:
      - DEBUG=1
```

当您使用多个 Compose 文件时，文件中的所有路径都相对于使用 `-f` 指定的第一个配置文件。您可以使用 `--project-directory` 选项来覆盖此基础路径。

使用带有 `-`（破折号）作为文件名的 `-f` 从标准输入读取配置。当使用标准输入时，配置中的所有路径都相对于当前工作目录。

`-f` 标志是可选的。如果您在命令行上不提供此标志，Compose 会遍历工作目录及其父目录，查找 `compose.yaml` 或 `docker-compose.yaml` 文件。

#### 指定单个 Compose 文件的路径
您可以使用 `-f` 标志指定不在当前目录中的 Compose 文件的路径，可以从命令行指定，也可以通过在 shell 或环境文件中设置 `COMPOSE_FILE` 环境变量来指定。

例如，假设您正在运行 Compose Rails 示例，并在名为 `sandbox/rails` 的目录中有一个 `compose.yaml` 文件。您可以使用类似 `docker compose pull` 的命令，通过使用 `-f` 标志从任何位置获取 db 服务的 postgres 镜像，如下所示：

```console
$ docker compose -f ~/sandbox/rails/compose.yaml pull db
```

#### 使用 OCI 发布的工件
您可以使用带有 `oci://` 前缀的 `-f` 标志来引用已发布到 OCI 注册表的 Compose 文件。这允许您将 Compose 配置作为 OCI 工件进行分发和版本控制。

要使用来自 OCI 注册表的 Compose 文件：

```console
$ docker compose -f oci://registry.example.com/my-compose-project:latest up
```

您还可以将 OCI 工件与本地文件结合使用：

```console
$ docker compose -f oci://registry.example.com/my-compose-project:v1.0 -f compose.override.yaml up
```

OCI 工件必须包含有效的 Compose 文件。您可以使用 `docker compose publish` 命令将 Compose 文件发布到 OCI 注册表。

#### 使用 git 仓库
您可以使用 `-f` 标志从 git 仓库引用 Compose 文件。Compose 支持各种 git URL 格式：

使用 HTTPS：
```console
$ docker compose -f https://github.com/user/repo.git up
```

使用 SSH：
```console
$ docker compose -f git@github.com:user/repo.git up
```

您可以指定特定的分支、标签或提交：
```console
$ docker compose -f https://github.com/user/repo.git@main up
$ docker compose -f https://github.com/user/repo.git@v1.0.0 up
$ docker compose -f https://github.com/user/repo.git@abc123 up
```

您还可以指定仓库中的子目录：
```console
$ docker compose -f https://github.com/user/repo.git#main:path/to/compose.yaml up
```

使用 git 资源时，Compose 将克隆仓库并使用指定的 Compose 文件。您可以将 git 资源与本地文件结合使用：

```console
$ docker compose -f https://github.com/user/repo.git -f compose.override.yaml up
```

### 使用 `-p` 指定项目名称

每个配置都有一个项目名称。Compose 使用以下机制按优先顺序设置项目名称：
- `-p` 命令行标志
- `COMPOSE_PROJECT_NAME` 环境变量
- 配置文件中的顶级 `name:` 变量（或使用 `-f` 指定的一系列配置文件中的最后一个 `name:`）
- 包含配置文件的项目目录的 `basename`（或包含使用 `-f` 指定的第一个配置文件的目录）
- 如果未指定配置文件，则为当前目录的 `basename`

项目名称只能包含小写字母、十进制数字、破折号和下划线，并且必须以小写字母或十进制数字开头。如果项目目录或当前目录的 `basename` 违反了此约束，则必须使用其他机制之一。

```console
$ docker compose -p my_project ps -a
NAME                 SERVICE    STATUS     PORTS
my_project_demo_1    demo       running

$ docker compose -p my_project logs
demo_1  | PING localhost (127.0.0.1): 56 data bytes
demo_1  | 64 bytes from 127.0.0.1: seq=0 ttl=64 time=0.095 ms
```

### 使用配置文件启用可选服务

使用 `--profile` 指定一个或多个活动配置文件。
调用 `docker compose --profile frontend up` 会启动具有 `frontend` 配置文件的服务以及未指定任何配置文件的服务。
您还可以启用多个配置文件，例如使用 `docker compose --profile frontend --profile debug up` 启用 `frontend` 和 `debug` 配置文件。

配置文件也可以通过 `COMPOSE_PROFILES` 环境变量设置。

### 配置并行度

使用 `--parallel` 指定并发引擎调用或构建的最大并行级别。
调用 `docker compose --parallel 1 pull` 会逐个拉取 Compose 文件中定义的可拉取镜像。

限制构建并发需要 Buildx 0.38.0 或更高版本。当服务通过 `additional_contexts`（`service:`）链接时，Buildx 会拒绝低于要构建的镜像数量的限制，因此 Compose 会忽略它并发出警告。

并行度也可以通过 `COMPOSE_PARALLEL_LIMIT` 环境变量设置。

### 设置环境变量

您可以为各种 docker compose 选项设置环境变量，包括 `-f`、`-p` 和 `--profiles` 标志。

设置 `COMPOSE_FILE` 环境变量等同于传递 `-f` 标志，
`COMPOSE_PROJECT_NAME` 环境变量与 `-p` 标志相同，
`COMPOSE_PROFILES` 环境变量等同于 `--profiles` 标志，
`COMPOSE_PARALLEL_LIMIT` 与 `--parallel` 标志相同。

如果在命令行上显式设置了标志，则会忽略关联的环境变量。

将 `COMPOSE_IGNORE_ORPHANS` 环境变量设置为 `true` 会阻止 docker compose 检测项目的孤立容器。

将 `COMPOSE_MENU` 环境变量设置为 `false` 会在以附加模式运行 `docker compose up` 时禁用帮助菜单。或者，您也可以运行 `docker compose up --menu=false` 来禁用帮助菜单。

### 使用干运行模式测试您的命令

使用 `--dry-run` 标志在不更改应用程序堆栈状态的情况下测试命令。
干运行模式会显示执行命令时 Compose 应用的所有步骤，例如：
```console
$ docker compose --dry-run up --build -d
[+] Pulling 1/1
 ✔ DRY-RUN MODE -  db Pulled                                                                                                                                                                                                               0.9s
[+] Running 10/8
 ✔ DRY-RUN MODE -    build service backend                                                                                                                                                                                                 0.0s
 ✔ DRY-RUN MODE -  ==> ==> writing image dryRun-754a08ddf8bcb1cf22f310f09206dd783d42f7dd                                                                                                                                                   0.0s
 ✔ DRY-RUN MODE -  ==> ==> naming to nginx-golang-mysql-backend                                                                                                                                                                            0.0s
 ✔ DRY-RUN MODE -  Network nginx-golang-mysql_default                                    Created                                                                                                                                           0.0s
 ✔ DRY-RUN MODE -  Container nginx-golang-mysql-db-1                                     Created                                                                                                                                           0.0s
 ✔ DRY-RUN MODE -  Container nginx-golang-mysql-backend-1                                Created                                                                                                                                           0.0s
 ✔ DRY-RUN MODE -  Container nginx-golang-mysql-proxy-1                                  Created                                                                                                                                           0.0s
 ✔ DRY-RUN MODE -  Container nginx-golang-mysql-db-1                                     Healthy                                                                                                                                           0.5s
 ✔ DRY-RUN MODE -  Container nginx-golang-mysql-backend-1                                Started                                                                                                                                           0.0s
 ✔ DRY-RUN MODE -  Container nginx-golang-mysql-proxy-1                                  Started                                     Started
```
从上面的示例中，您可以看到第一步是拉取 `db` 服务定义的镜像，然后构建 `backend` 服务。
接下来，创建容器。`db` 服务启动，而 `backend` 和 `proxy` 等待 `db` 服务健康后再启动。

干运行模式适用于几乎所有命令。您不能将干运行模式用于不更改 Compose 堆栈状态的命令，例如 `ps`、`ls`、`logs` 等。

## 子命令

| 命令 | 描述 |
|---------|-------------|
| [`docker compose attach`](/reference/cli/docker/compose/attach) | 将本地标准输入、输出和错误流附加到服务的运行容器 |
| [`docker compose bridge`](/reference/cli/docker/compose/bridge/) | 将 compose 文件转换为另一个模型 |
| [`docker compose build`](/reference/cli/docker/compose/build) | 构建或重建服务 |
| [`docker compose commit`](/reference/cli/docker/compose/commit) | 从服务容器的更改创建新镜像 |
| [`docker compose config`](/reference/cli/docker/compose/config) | 以规范格式解析、解析和渲染 compose 文件 |
| [`docker compose convert`](/reference/cli/docker/compose/convert) | 将 compose 文件转换为平台的规范格式 |
| [`docker compose cp`](/reference/cli/docker/compose/cp) | 在服务容器和本地文件系统之间复制文件/文件夹 |
| [`docker compose create`](/reference/cli/docker/compose/create) | 为服务创建容器 |
| [`docker compose down`](/reference/cli/docker/compose/down) | 停止并删除容器、网络 |
| [`docker compose alpha dry-run`](/reference/cli/docker/compose/alpha/dry-run) | 实验性 - 干运行命令允许您在不应用更改的情况下测试命令 |
| [`docker compose events`](/reference/cli/docker/compose/events) | 从容器接收实时事件 |
| [`docker compose exec`](/reference/cli/docker/compose/exec) | 在运行的容器中执行命令 |
| [`docker compose export`](/reference/cli/docker/compose/export) | 将服务容器的文件系统导出为 tar 归档 |
| [`docker compose images`](/reference/cli/docker/compose/images) | 列出已创建容器使用的镜像 |
| [`docker compose kill`](/reference/cli/docker/compose/kill) | 强制停止服务容器 |
| [`docker compose logs`](/reference/cli/docker/compose/logs) | 查看容器的输出 |
| [`docker compose ls`](/reference/cli/docker/compose/ls) | 列出正在运行的 compose 项目 |
| [`docker compose pause`](/reference/cli/docker/compose/pause) | 暂停服务 |
| [`docker compose port`](/reference/cli/docker/compose/port) | 列出端口映射或打印服务特定映射的公共端口 |
| [`docker compose ps`](/reference/cli/docker/compose/ps) | 列出容器 |
| [`docker compose publish`](/reference/cli/docker/compose/publish) | 发布 compose 应用程序 |
| [`docker compose pull`](/reference/cli/docker/compose/pull) | 拉取服务镜像 |
| [`docker compose push`](/reference/cli/docker/compose/push) | 推送服务镜像 |
| [`docker compose restart`](/reference/cli/docker/compose/restart) | 重启服务容器 |
| [`docker compose rm`](/reference/cli/docker/compose/rm) | 删除已停止的服务容器 |
| [`docker compose run`](/reference/cli/docker/compose/run) | 在服务上运行一次性命令 |
| [`docker compose alpha scale`](/reference/cli/docker/compose/alpha/scale) | 扩展服务 |
| [`docker compose scale`](/reference/cli/docker/compose/scale) | 扩展服务 |
| [`docker compose start`](/reference/cli/docker/compose/start) | 启动服务 |
| [`docker compose stats`](/reference/cli/docker/compose/stats) | 显示容器资源使用统计信息的实时流 |
| [`docker compose stop`](/reference/cli/docker/compose/stop) | 停止服务 |
| [`docker compose top`](/reference/cli/docker/compose/top) | 显示正在运行的进程 |
| [`docker compose unpause`](/reference/cli/docker/compose/unpause) | 取消暂停服务 |
| [`docker compose up`](/reference/cli/docker/compose/up) | 创建并启动容器 |
| [`docker compose version`](/reference/cli/docker/compose/version) | 显示 Docker Compose 版本信息 |
| [`docker compose volumes`](/reference/cli/docker/compose/volumes) | 列出卷 |
| [`docker compose wait`](/reference/cli/docker/compose/wait) | 阻塞直到所有（或指定的）服务的容器停止 |
| [`docker compose alpha watch`](/reference/cli/docker/compose/alpha/watch) | 监视服务的构建上下文，并在文件更新时重建/刷新容器 |
| [`docker compose watch`](/reference/cli/docker/compose/watch) | 监视服务的构建上下文，并在文件更新时重建/刷新容器 |
