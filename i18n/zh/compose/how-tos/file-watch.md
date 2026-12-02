---
title: 使用 Compose Watch
description: 使用文件监视在你工作时自动更新运行中的服务
---

# 使用 Compose Watch

> **需要:** Docker Compose [2.22.0](https://github.com/docker/compose/releases/tag/v2.22.0) 及更高版本

`watch` 属性在你编辑和保存代码时自动更新和预览正在运行的 Compose 服务。对于许多项目来说,一旦 Compose 运行,这就实现了一个无需干预的开发工作流程,因为服务在你保存工作时会自动更新。

`watch` 遵循以下文件路径规则:
* 所有路径都相对于项目目录,忽略文件模式除外
* 目录被递归监视
* 不支持 Glob 模式
* 应用来自 `.dockerignore` 的规则
  * 使用 `ignore` 选项定义要忽略的其他路径(相同语法)
  * 常见 IDE (Vim、Emacs、JetBrains 等)的临时/备份文件会自动被忽略
  * `.git` 目录会自动被忽略

你不需要为 Compose 项目中的所有服务打开 `watch`。在某些情况下,只有项目的一部分,例如 JavaScript 前端,可能适合自动更新。

Compose Watch 旨在与使用 `build` 属性从本地源代码构建的服务一起工作。它不跟踪依赖于由 `image` 属性指定的预构建镜像的服务的更改。

## Compose Watch 与绑定挂载

Compose 支持在服务容器内共享主机目录。Watch 模式不会取代此功能,而是作为专门适合在容器中开发的伴侣而存在。

更重要的是,`watch` 允许比绑定挂载实用的更大粒度。Watch 规则允许你忽略监视树中的特定文件或整个目录。

例如,在 JavaScript 项目中,忽略 `node_modules/` 目录有两个好处:
* 性能。在某些配置中,具有许多小文件的文件树可能会导致高 I/O 负载
* 多平台。如果主机操作系统或架构与容器不同,则无法共享编译的工件

例如,在 Node.js 项目中,不建议同步 `node_modules/` 目录。尽管 JavaScript 是解释型的,但 `npm` 包可以包含不跨平台可移植的原生代码。

## 配置

`watch` 属性定义了一个规则列表,这些规则根据本地文件更改控制自动服务更新。

每个规则都需要一个 `path` 模式和在检测到修改时采取的 `action`。`watch` 有两种可能的操作,根据 `action`,可能接受或需要其他字段。

Watch 模式可以与许多不同的语言和框架一起使用。具体的路径和规则将因项目而异,但概念保持不变。

### 先决条件

为了正常工作,`watch` 依赖于常见的可执行文件。确保你的服务镜像包含以下二进制文件:
* stat
* mkdir
* rmdir

`watch` 还要求容器的 `USER` 可以写入目标路径,以便它可以更新文件。一个常见的模式是使用 Dockerfile 中的 `COPY` 指令将初始内容复制到容器中。要确保此类文件由配置的用户拥有,请使用 `COPY --chown` 标志:

```dockerfile
# 以非特权用户身份运行
FROM node:18
RUN useradd -ms /bin/sh -u 1001 app
USER app

# 安装依赖项
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm install

# 将源文件复制到应用程序目录
COPY --chown=app:app . /app
```

### `action`

#### Sync

如果 `action` 设置为 `sync`,Compose 确保对主机上的文件所做的任何更改都会自动与服务容器内的相应文件匹配。

`sync` 非常适合支持"热重载"或等效功能的框架。

更一般地,`sync` 规则可以在许多开发用例中代替绑定挂载使用。

#### Rebuild

如果 `action` 设置为 `rebuild`,Compose 会使用 BuildKit 自动构建一个新镜像并替换正在运行的服务容器。

行为与运行 `docker compose up --build <svc>` 相同。

Rebuild 非常适合编译语言,或者作为对需要完全镜像重建的特定文件(例如 `package.json`)修改的回退。

> [!NOTE]
>
> 当服务被重建时,先前的镜像版本会变成悬空状态。默认情况下,Compose 在每次重建后移除这些被取代的悬空镜像,以避免累积未使用的层。要保留它们,请使用 `docker compose watch --prune=false`。

#### Sync + Restart

如果 `action` 设置为 `sync+restart`,Compose 会将你的更改与服务容器同步并重新启动它们。

`sync+restart` 非常适合配置文件更改的情况,你不需要重建镜像,只需重新启动服务容器的主进程。例如,当你更新数据库配置或 `nginx.conf` 文件时,它将工作得很好。

>[!TIP]
>
> 通过[镜像层缓存](/build/cache/)和[多阶段构建](/build/building/multi-stage)优化你的 `Dockerfile` 以实现快速增量重建。

### `path` 和 `target`

`target` 字段控制路径如何映射到容器中。

对于 `path: ./app/html` 和对 `./app/html/index.html` 的更改:

* `target: /app/html` -> `/app/html/index.html`
* `target: /app/static` -> `/app/static/index.html`
* `target: /assets` -> `/assets/index.html`

### `ignore`

`ignore` 模式相对于当前 `watch` 操作中定义的 `path`,而不是相对于项目目录。在下面的示例 1 中,忽略路径将相对于 `path` 属性中指定的 `./web` 目录。

### `initial_sync`

使用 `sync+x` 操作时,`initial_sync` 属性告诉 Compose 在启动新的监视会话之前确保作为定义的 `path` 一部分的文件是最新的。

## 示例 1

这个最小示例针对具有以下结构的 Node.js 应用程序:
```text
myproject/
├── web/
│   ├── App.jsx
│   ├── index.js
│   └── node_modules/
├── Dockerfile
├── compose.yaml
└── package.json
```

```yaml
services:
  web:
    build: .
    command: npm start
    develop:
      watch:
        - action: sync
          path: ./web
          target: /src/web
          initial_sync: true
          ignore:
            - node_modules/
        - action: rebuild
          path: package.json
```

在此示例中,运行 `docker compose up --watch` 时,会使用从项目根目录中的 `Dockerfile` 构建的镜像启动 `web` 服务的容器。`web` 服务运行 `npm start` 命令,然后启动应用程序的开发版本,在打包器(Webpack、Vite、Turbopack 等)中启用热模块重载。

服务启动后,监视模式开始监视目标目录和文件。然后,每当 `web/` 目录中的源文件发生更改时,Compose 会将文件同步到容器内 `/src/web` 下的相应位置。例如,`./web/App.jsx` 被复制到 `/src/web/App.jsx`。

复制后,打包器会在不重启的情况下更新正在运行的应用程序。

在这种情况下,`ignore` 规则将应用于 `myproject/web/node_modules/`,而不是 `myproject/node_modules/`。

与源代码文件不同,添加新依赖项无法即时完成,因此每当 `package.json` 更改时,Compose 会重建镜像并重新创建 `web` 服务容器。

这种模式可以遵循许多语言和框架,例如使用 Flask 的 Python:Python 源文件可以同步,而对 `requirements.txt` 的更改应该触发重建。

## 示例 2 

调整前面的示例以演示 `sync+restart`:

```yaml
services:
  web:
    build: .
    command: npm start
    develop:
      watch:
        - action: sync
          path: ./web
          target: /app/web
          ignore:
            - node_modules/
        - action: sync+restart
          path: ./proxy/nginx.conf
          target: /etc/nginx/conf.d/default.conf

  backend:
    build:
      context: backend
      target: builder
```

此设置演示了如何在 Docker Compose 中使用 `sync+restart` 操作来高效开发和测试具有前端 Web 服务器和后端服务的 Node.js 应用程序。配置确保对应用程序代码和配置文件的更改被快速同步和应用,`web` 服务根据需要重新启动以反映更改。

## 使用 `watch`

1. 将 `watch` 部分添加到 `compose.yaml` 中的一个或多个服务。
2. 运行 `docker compose up --watch` 来构建和启动 Compose 项目并启动文件监视模式。
3. 使用你喜欢的 IDE 或编辑器编辑服务源文件。

> [!NOTE]
>
> 如果你不想让应用程序日志与(重新)构建日志和文件系统同步事件混在一起,Watch 也可以与专用的 `docker compose watch` 命令一起使用。

> [!TIP]
>
> 查看 [`dockersamples/avatars`](https://github.com/dockersamples/avatars),或 [Docker 文档的本地设置](https://github.com/docker/docs/blob/main/CONTRIBUTING.md)以获取 Compose `watch` 的演示。

## 参考

- [Compose Develop 规范](/reference/compose-file/develop)
