---
title: Docker Compose 快速入门
description: 通过本实践教程学习如何使用 Docker Compose，从定义应用程序依赖项到体验各种命令。
---

# Docker Compose 快速入门

本教程旨在通过指导你开发一个基本的 Python Web 应用程序，来介绍 Docker Compose 的基本概念。

使用 Flask 框架，该应用程序在 Redis 中实现了一个访问计数器，提供了 Docker Compose 如何应用于 Web 开发场景的实际示例。即使你不熟悉 Python，这里演示的概念也应该能够理解。

## 前提条件

确保你已经：

- [安装了最新版本的 Docker Compose](/compose/install/)
- 对 Docker 概念和 Docker 工作原理有基本了解

## 步骤 1：设置项目

1. 为项目创建一个目录：

   ```console
   $ mkdir compose-demo
   $ cd compose-demo
   ```

2. 在项目目录中创建 `app.py` 并添加以下内容：

   ```python
   import os
   import redis
   from flask import Flask

   app = Flask(__name__)
   cache = redis.Redis(
       host=os.getenv("REDIS_HOST", "redis"),
       port=int(os.getenv("REDIS_PORT", "6379")),
   )

   @app.route("/")
   def hello():
       count = cache.incr("hits")
       return f"Hello from Docker! I have been seen {count} time(s).\n"
   ```

   该应用从环境变量中读取其 Redis 连接详细信息，并使用合理的默认值，因此它可以开箱即用。

3. 在项目目录中创建 `requirements.txt` 并添加以下内容：

   ```text
   flask
   redis
   ```

4. 创建一个 `Dockerfile`：

   ```dockerfile
   # syntax=docker/dockerfile:1
   
   # 使用 Python 3.12 镜像构建镜像
   FROM python:3.12-alpine
   
   # 将工作目录设置为 `/code`
   WORKDIR /code
   
   # 设置 `flask` 命令使用的环境变量
   ENV FLASK_APP=app.py
   ENV FLASK_RUN_HOST=0.0.0.0
   
   # 安装 `gcc` 和其他依赖项
   RUN apk add --no-cache gcc musl-dev linux-headers
   
   # 复制 `requirements.txt`
   COPY requirements.txt .
   
   # 安装 Python 依赖项
   RUN pip install -r requirements.txt
   
   # 将项目中的当前目录 `.` 复制到镜像中的工作目录 `.`
   COPY . .
   
   EXPOSE 5000
   
   # 将容器的默认命令设置为 `flask run --debug`
   CMD ["flask", "run", "--debug"]
   ```

   > [!IMPORTANT]
   >
   > 确保文件名为 `Dockerfile`，不带扩展名。某些编辑器会自动添加 `.txt`，
   > 这会导致构建失败。

   有关如何编写 Dockerfile 的更多信息，请参阅 [Dockerfile 参考](/reference/dockerfile)。

5. 创建一个 `.env` 文件来保存配置值：

   ```text
   APP_PORT=8000
   REDIS_HOST=redis
   REDIS_PORT=6379
   ```

   Compose 会自动读取 `.env` 并使这些值可用于在你的 `compose.yaml` 中进行插值。
   对于这个示例，收益不大，但在实践中，将配置保留在 Compose 文件之外可以更容易地：
   - 在不同环境之间更改值而无需编辑 YAML
   - 避免将机密提交到版本控制
   - 在多个服务之间重用值

6. 创建一个 `.dockerignore` 文件，以防止不必要的文件进入构建上下文：

   ```text
   .env
   *.pyc
   __pycache__
   redis-data
   ```

   Docker 在构建镜像时会将项目目录中的所有内容发送到守护进程。
   如果没有 `.dockerignore`，这包括你的 `.env` 文件（可能包含机密）和
   任何缓存的 Python 字节码。排除它们可以保持构建速度并避免意外
   将敏感值烘焙到镜像层中。

## 步骤 2：定义并启动服务

Compose 简化了对整个应用程序堆栈的控制，使在单个 YAML 配置文件中管理服务、网络和卷变得容易。

1. 在项目目录中创建 `compose.yaml` 并粘贴以下内容：

   ```yaml
   services:
     web:
       build: .
       ports:
         - "${APP_PORT}:5000"
       environment:
         - REDIS_HOST=${REDIS_HOST}
         - REDIS_PORT=${REDIS_PORT}

     redis:
       image: redis:alpine
   ```

   此 Compose 文件定义了两个服务：

   - `web` 服务使用从当前目录中的 `Dockerfile` 构建的镜像。它将主机上的端口 `8000` 映射到容器上的端口 `5000`，这是 Flask 默认监听的端口。

   - `redis` 服务使用从 Docker Hub 注册表拉取的公共 [Redis](https://registry.hub.docker.com/_/redis/) 镜像。

   有关 `compose.yaml` 文件的更多信息，请参阅 [Compose 工作原理](/compose/intro/compose-application-model)。

2. 启动你的应用程序：

   ```console
   $ docker compose up
   ```

   只需一个命令，你就可以从配置文件创建并启动所有服务。Compose 构建你的 Web 镜像，拉取 Redis 镜像，并启动两个容器。

3. 打开 `http://localhost:8000`。你应该看到：

   ```text
   Hello from Docker! I have been seen 1 time(s).
   ```

   刷新页面 — 每次访问时计数器都会递增。

   这个最小设置可以工作，但它有两个问题，你将在接下来的步骤中修复：

   - 启动竞争：`web` 与 `redis` 同时启动。如果 Redis 还没有准备好，
   Flask 应用将无法连接并崩溃。
   - 没有持久化：如果你运行 `docker compose down` 然后运行 `docker compose up`，
   计数器会重置为零。`docker compose down` 会删除容器，并随之删除
   写入容器可写层的任何数据。`docker compose stop` 会保留
   容器，因此数据得以保留，但在生产环境中你不能依赖这一点，因为容器会定期被替换。

4. 在继续之前停止堆栈：

   ```console
   $ docker compose down
   ```

## 步骤 3：使用健康检查修复启动竞争

要修复启动竞争，Compose 需要等待 `redis` 确认健康后再启动 `web`。

1. 更新 `compose.yaml`：

   ```yaml
   services:
     web:
       build: .
       ports:
         - "${APP_PORT}:5000"
       environment:
         - REDIS_HOST=${REDIS_HOST}
         - REDIS_PORT=${REDIS_PORT}
       depends_on:
         redis:
           condition: service_healthy

     redis:
       image: redis:alpine
       healthcheck:
         test: ["CMD", "redis-cli", "ping"]
         interval: 5s
         timeout: 3s
         retries: 5
         start_period: 10s
   ```

   `healthcheck` 块告诉 Compose 如何测试 Redis 是否准备好：

   - `test` 是 Compose 在容器内运行以检查其健康状况的命令。
     `redis-cli ping` 连接到 Redis 并期望得到 `PONG` 响应 — 如果得到响应，
     容器就是健康的。
   - `start_period` 给 Redis 10 秒的初始化时间，然后才开始健康检查。
     在此窗口期间的任何失败都不会计入重试限制。
   - `interval` 在启动期过后每 5 秒运行一次检查。
   - `timeout` 给每次检查 3 秒的响应时间，超时则视为失败。
   - `retries` 设置允许多少次连续失败，然后 Compose 才会将容器标记为
     不健康。使用 `interval: 5s` 和 `retries: 5`，Compose 最多会等待
     25 秒才放弃。

2. 启动堆栈以确认顺序已修复：

   ```console
   $ docker compose up
   ```

   你应该看到类似以下内容：

   ```text
   [+] Running 2/2
   ✔ Container compose-demo-redis-1  Healthy                       0.0s
   ```

3. 打开 `http://localhost:8000` 确认应用仍在工作，然后在继续之前停止堆栈：

   ```console
   $ docker compose down
   ```

## 步骤 4：启用 Compose Watch 以实现实时更新

如果没有 Compose Watch，每次代码更改都需要你停止堆栈、重建镜像并重启容器。Compose Watch 通过在你保存文件时自动将更改同步到运行中的容器来消除这个循环。

1. 更新 `compose.yaml`，在 `web` 服务中添加 `develop.watch` 块：
   
   ```yaml
   services:
     web:
       build: .
       ports:
         - "${APP_PORT}:5000"
       environment:
         - REDIS_HOST=${REDIS_HOST}
         - REDIS_PORT=${REDIS_PORT}
       depends_on:
         redis:
           condition: service_healthy
       develop:
         watch:
           - action: sync+restart
             path: .
             target: /code
           - action: rebuild
             path: requirements.txt

     redis:
       image: redis:alpine
       healthcheck:
         test: ["CMD", "redis-cli", "ping"]
         interval: 5s
         timeout: 3s
         retries: 5
         start_period: 10s
   ```

   `watch` 块定义了两条规则：
   - `sync+restart` 操作监视主机上的项目目录（`.`）。当文件更改时，Compose 将任何更改的文件复制到运行中的容器内的 `/code`，然后重启容器。因为容器在更新的文件已就位的情况下重启，Flask 启动时直接读取新代码 — 无需手动重建或重启。
   - `requirements.txt` 上的 `rebuild` 操作在你添加新依赖项时触发完整的镜像重建，因为安装包需要重建镜像，而不仅仅是同步文件。
   
2. 启用 Watch 启动堆栈：

   ```console
   $ docker compose up --watch
   ```

3. 进行实时更改。打开 `app.py` 并更新问候语：

   ```python
   return f"Hello from Compose Watch! I have been seen {count} time(s).\n"
   ```

4. 保存文件。Compose Watch 会立即检测到更改并同步它：

   ```text
   Syncing service "web" after changes were detected
   ```

5. 刷新 `http://localhost:8000`。更新的问候语出现，无需任何重启，
   计数器应该仍在递增。

6. 在继续之前停止堆栈：

   ```console
   $ docker compose down
   ```

   有关 Compose Watch 工作原理的更多信息，请参阅 [使用 Compose Watch](/compose/how-tos/file-watch)。

## 步骤 5：使用命名卷持久化数据

每次停止和重启堆栈时，访问计数器都会重置为零。Redis 数据
存储在容器内部，因此在容器被删除时会消失。命名
卷通过将数据存储在主机上、容器生命周期之外来解决这个问题。

1. 更新 `compose.yaml`：

   ```yaml
   services:
     web:
       build: .
       ports:
         - "${APP_PORT}:5000"
       environment:
         - REDIS_HOST=${REDIS_HOST}
         - REDIS_PORT=${REDIS_PORT}
       depends_on:
         redis:
           condition: service_healthy
       develop:
         watch:
           - action: sync+restart
             path: .
             target: /code
           - action: rebuild
             path: requirements.txt

     redis:
       image: redis:alpine
       volumes:
         - redis-data:/data
       healthcheck:
         test: ["CMD", "redis-cli", "ping"]
         interval: 5s
         timeout: 3s
         retries: 5
         start_period: 10s

   volumes:
     redis-data:
   ```

   `redis.volumes` 下的 `redis-data:/data` 条目在 `/data` 路径挂载命名卷，这是 Redis
   写入其数据文件的路径。顶级 `volumes` 键将其注册到 Docker，以便它
   在 `compose down` 和 `compose up` 周期之间持久化。

2. 使用 `docker compose up --watch` 启动堆栈，刷新 `http://localhost:8000` 几次以累积计数。

3. 使用 `docker compose down` 拆除堆栈，然后使用 `docker compose up --watch` 再次启动它。

4. 打开 `http://localhost:8000` — 计数器从之前停止的地方继续。

5. 现在使用 `docker compose down -v` 重置计数器。

   `-v` 标志会删除命名卷以及容器。有意使用此标志 — 它会永久删除存储的数据。

## 步骤 6：使用多个 Compose 文件构建项目

随着应用程序的增长，单个 `compose.yaml` 变得更难维护。`include`
顶级元素允许你将服务拆分到多个文件中，同时保持它们作为
同一应用程序的一部分。

当不同的团队拥有堆栈的不同部分，或者当
你想要在项目之间重用基础设施定义时，这特别有用。

1. 在项目目录中创建一个名为 `infra.yaml` 的新文件，并将 Redis 服务和卷移入其中：

   ```yaml
   services:
     redis:
       image: redis:alpine
       volumes:
         - redis-data:/data
       healthcheck:
         test: ["CMD", "redis-cli", "ping"]
         interval: 5s
         timeout: 3s
         retries: 5
         start_period: 10s

   volumes:
     redis-data:
   ```

2. 更新 `compose.yaml` 以包含 `infra.yaml`：

   ```yaml
   include:
      - path: ./infra.yaml
   services:
     web:
       build: .
       ports:
         - "${APP_PORT}:5000"
       environment:
         - REDIS_HOST=${REDIS_HOST}
         - REDIS_PORT=${REDIS_PORT}
       depends_on:
         redis:
           condition: service_healthy
       develop:
         watch:
           - action: sync+restart
             path: .
             target: /code
           - action: rebuild
             path: requirements.txt
   ```

3. 运行应用程序以确认一切仍然正常：

   ```console
   $ docker compose up --watch
   ```

   Compose 在启动时合并两个文件。`web` 服务仍然可以通过名称引用 `redis`，
   因为所有包含的服务共享相同的默认网络。

   这是一个简化的示例，但它演示了 `include` 的基本原理以及它如何使将复杂应用程序模块化为子 Compose 文件变得更容易。有关 `include` 和使用多个 Compose 文件的更多信息，请参阅 [使用多个 Compose 文件](/compose/how-tos/multiple-compose-files/)。

4. 在继续之前停止堆栈：

   ```console
   $ docker compose down
   ```

## 步骤 7：检查和调试运行中的堆栈

有了完全配置的堆栈，你可以观察容器内部发生的事情，
而无需停止任何东西。此步骤涵盖了用于检查解析的配置、流式传输日志和在运行中的容器内运行命令的核心命令。

在启动堆栈之前，验证 Compose 已解析你的 `.env` 变量并
正确合并了所有文件：

```console
$ docker compose config
```

`docker compose config` 不需要堆栈运行 — 它纯粹从你的文件工作。输出中有几点值得注意：

- `${APP_PORT}`、`${REDIS_HOST}` 和 `${REDIS_PORT}` 都已被
  你的 `.env` 文件中的值替换。
- 短格式端口表示法（`"8000:5000"`）被扩展为其规范字段
  （`target`、`published`、`protocol`）。
- 默认网络和卷名称被显式化，前缀为项目名称
  `compose-demo`。
- 输出是完全解析的配置，通过 `include` 引入的任何文件都合并为单个视图。

每当你想确认 Compose 实际将应用什么时，请使用 `docker compose config`，
特别是在调试变量替换或使用多个 Compose 文件时。

现在以分离模式启动堆栈，以便终端保持空闲以执行后续命令：

```console
$ docker compose up -d
```

### 从所有服务流式传输日志

```console
$ docker compose logs -f
```

`-f` 标志实时跟踪日志流，将两个容器的输出交错显示，并带有颜色编码的服务名称前缀。刷新 `http://localhost:8000` 几次，观察 Flask 请求日志出现。要跟踪单个服务的日志，
传递其名称：

```console
$ docker compose logs -f web
```

按 `Ctrl+C` 停止跟踪日志。容器继续运行。

### 在运行中的容器内运行命令

`docker compose exec` 在已运行的容器内运行命令，而无需
启动新容器。这是实时调试的主要工具。

#### 验证环境变量设置正确

```console
$ docker compose exec web env | grep REDIS
```

```text
REDIS_HOST=redis
REDIS_PORT=6379
```

#### 测试 `web` 容器是否可以使用服务名称作为主机名访问 Redis

```console
$ docker compose exec web python -c "import redis; r = redis.Redis(host='redis'); print(r.ping())"
```

```text
True
```

这使用与你的应用相同的 `redis` 库，因此 `True` 响应确认
服务发现、网络和 Redis 连接都端到端地工作。

#### 检查 Redis 中访问计数器的实时值

```console
$ docker compose exec redis redis-cli GET hits
```

## 下一步

- [探索完整的 Compose 命令列表](/reference/cli/docker/compose/)
- [探索 Compose 文件参考](/reference/compose-file/)
- [查看 LinkedIn Learning 上的 Learning Docker Compose 视频](https://www.linkedin.com/learning/learning-docker-compose/)
- [了解如何在 Compose 中设置环境变量](/compose/how-tos/environment-variables/set-environment-variables)
- [了解如何打包和分发 Compose 应用](/compose/how-tos/oci-artifact)
