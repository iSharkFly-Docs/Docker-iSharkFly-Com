---
title: Compose Develop 规范
description: 了解 Compose Develop 规范
---

# Compose Develop 规范

> [!NOTE] 
>
> 这是 Compose 规范的可选部分。

Develop 让 Compose 专注于在本地机器上运行应用程序的开发用例。它还支持一些开发钩子来提高本地工作流的速度,也称为"内循环"。

本页定义了 Compose 如何高效地协助您,并定义了 Compose 设置的开发约束和工作流。只有 Compose 文件服务的一个子集可能需要 `develop` 子部分。

## 说明性示例

```yaml
services:
  frontend:
    image: example/webapp
    build: ./webapp
    develop:
      watch: 
        # 同步静态内容
        - path: ./webapp/html
          action: sync
          target: /var/www
          ignore:
            - node_modules/

  backend:
    image: example/backend
    build: ./backend
    develop:
      watch: 
        # 重建镜像并重新创建服务
        - path: ./backend/src
          action: rebuild
```

## 属性

`develop` 子部分定义了 Compose 应用的配置选项,以通过优化的工作流在服务开发期间协助您。

### `watch`

`watch` 属性定义了一组规则,用于根据本地文件更改控制自动服务更新。`watch` 是一个序列,序列中的每个单独项定义了 Compose 应用的规则来监控源代码的更改。有关更多信息,请参阅[使用 Compose Watch](/compose/how-tos/file-watch)。

#### `action`

`action` 定义检测到更改时要采取的操作。如果 `action` 设置为:

- `rebuild`: Compose 根据 `build` 部分重建服务镜像,并使用更新的镜像重新创建服务。
- `restart`: Compose 重启服务容器。
- `sync`: Compose 保持现有服务容器运行,但根据 `target` 属性将源文件与容器内容同步。
- `sync+restart`: Compose 根据 `target` 属性将源文件与容器内容同步,然后重启容器。
- `sync+exec`: Compose 根据 `target` 属性将源文件与容器内容同步,然后在容器内执行命令。

#### `exec`

`exec` 仅在 `action` 设置为 `sync+exec` 时相关。与[服务钩子](/reference/compose-file/services#post_start)一样,`exec` 用于定义容器启动后要在其中运行的命令。

- `command`: 指定容器启动后要运行的命令。此属性是必需的,您可以选择使用 shell 形式或 exec 形式。
- `user`: 运行命令的用户。如果未设置,则使用与主服务命令相同的用户运行命令。
- `privileged`: 让命令以特权访问权限运行。
- `working_dir`: 运行命令的工作目录。如果未设置,则在与主服务命令相同的工作目录中运行。
- `environment`: 设置运行命令的环境变量。虽然命令继承为服务主命令定义的环境变量,但此部分允许您添加新变量或覆盖现有变量。

```yaml
services:
  frontend:
    image: ...
    develop:
      watch: 
        # 同步内容然后运行命令以重新加载服务而不中断
        - path: ./etc/config
          action: sync+exec
          target: /etc/config/
          exec:
            command: app reload
```

#### `ignore`

`ignore` 属性用于定义要忽略的路径模式列表。任何匹配模式的更新文件,或属于匹配模式的文件夹的文件,都不会触发服务重新创建。
语法与 `.dockerignore` 文件相同:

- `*` 匹配文件名中的 0 个或多个字符。
- `?` 匹配文件名中的单个字符。
- `*/*` 匹配具有任意名称的两个嵌套文件夹
- `**` 匹配任意数量的嵌套文件夹

如果构建上下文包含 `.dockerignore` 文件,则此文件中的模式将作为 `ignores` 文件的隐式内容加载,并附加 Compose 模型中设置的值。

#### `include`

有时选择要监视的文件比使用 `ignore` 声明不应监视的文件更容易。

`include` 属性用于定义一个模式或模式列表,用于考虑要监视的路径。
只有匹配这些模式的文件才会在应用监视规则时被考虑。语法与 `ignore` 相同。

```yaml
services:
  backend:
    image: example/backend
    develop:
      watch: 
        # 重建镜像并重新创建服务
        - path: ./src
          include: "*.go"  
          action: rebuild
```

> [!NOTE]
> 
> 在许多情况下,`include` 模式以通配符(`*`)字符开头。这在 YAML 语法中具有特殊含义,用于定义[别名节点](https://yaml.org/spec/1.2.2/#alias-nodes),因此您必须用引号包装模式表达式。

#### `initial_sync`

使用 `sync+x` 操作时,确保容器内的文件在新监视会话开始时是最新的会很有用。

`initial_sync` 属性指示 Compose 运行时,如果服务的容器已经存在,则检查来自 path 属性的文件是否在服务容器内同步。

#### `path`

`path` 属性定义要监控更改的源代码路径(相对于项目目录)。路径内任何文件的更新,只要不匹配任何 `ignore` 规则,就会触发配置的操作。

#### `target`

`target` 属性仅在 `action` 配置为 `sync` 时适用。`path` 内有更改的文件与容器的文件系统同步,以便后者始终使用最新内容运行。
