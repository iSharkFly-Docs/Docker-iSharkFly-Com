---
title: 在 Docker Compose 中定义和管理卷
description: 使用顶级 volumes 元素控制如何声明卷以及如何在服务之间共享卷。
---

# 在 Docker Compose 中定义和管理卷

卷是由容器引擎实现的持久数据存储。Compose 提供了一种中立的方式让服务挂载卷,以及配置参数将它们分配给基础设施。顶级 `volumes` 声明允许您配置可在多个服务之间重用的命名卷。

要在多个服务之间使用卷,您必须使用 `services` 顶级元素中的 [volumes](/reference/compose-file/container-spec#volumes) 属性显式授予每个服务访问权限。`volumes` 属性具有提供更精细控制的附加语法。

> [!TIP]
>
> 使用大型仓库或单体仓库,或者虚拟文件系统无法再随代码库扩展?
> Compose 现在利用[同步文件共享](/desktop/features/synchronized-file-sharing)并自动为绑定挂载创建文件共享。
> 确保您已使用付费订阅登录 Docker,并在 Docker Desktop 的设置中启用了**访问实验性功能**和**使用 Compose 管理同步文件共享**。

## 示例

以下示例显示了一个双服务设置,其中数据库的数据目录作为名为 `db-data` 的卷与另一个服务共享,以便可以定期备份。

```yml
services:
  backend:
    image: example/database
    volumes:
      - db-data:/etc/data

  backup:
    image: backup-service
    volumes:
      - db-data:/var/lib/backup/data

volumes:
  db-data:
```

`db-data` 卷分别挂载在 backup 和 backend 的 `/var/lib/backup/data` 和 `/etc/data` 容器路径上。

运行 `docker compose up` 会创建卷(如果它尚不存在)。否则,将使用现有卷,如果在 Compose 之外手动删除,则会重新创建。

## 属性

顶级 `volumes` 部分下的条目可以为空,在这种情况下,它使用容器引擎创建卷的默认配置。您也可以选择使用以下键进行配置:

### `driver`

指定应使用哪个卷驱动程序。如果驱动程序不可用,Compose 返回错误且不部署应用程序。

```yml
volumes:
  db-data:
    driver: foobar
```

### `driver_opts`

`driver_opts` 指定一个选项列表作为键值对传递给此卷的驱动程序。这些选项取决于驱动程序。

```yml
volumes:
  example:
    driver_opts:
      type: "nfs"
      o: "addr=10.40.0.199,nolock,soft,rw"
      device: ":/docker/example"
```

如果您想要命名的绑定挂载,请使用带有 `driver_opts` 的 `local` 驱动程序。此模式为 Compose 卷提供一个稳定的名称,同时将其映射到特定的主机路径:

```yaml
volumes:
  app-data:
    driver: local
    driver_opts:
      type: none
      o: bind
      device: /srv/app-data # 必须是绝对主机路径且已存在
```

`type`、`o` 和 `device` 键被传递给本地驱动程序。对于单个服务上的一次性主机路径挂载,请参阅[绑定挂载](/engine/storage/bind-mounts)。

### `external`

如果设置为 `true`:
 - `external` 指定此卷已存在于平台上,其生命周期在应用程序之外管理。然后 Compose 不会创建卷,如果卷不存在则返回错误。
 - 除 `name` 之外的所有其他属性都不相关。如果 Compose 检测到任何其他属性,它会将 Compose 文件拒绝为无效。

在以下示例中,Compose 不会尝试创建名为 `{project_name}_db-data` 的卷,而是查找一个简单地名为 `db-data` 的现有卷,并将其挂载到 `backend` 服务的容器中。

```yml
services:
  backend:
    image: example/database
    volumes:
      - db-data:/etc/data

volumes:
  db-data:
    external: true
```

### `labels`

`labels` 用于向卷添加元数据。您可以使用数组或字典。

建议您使用反向 DNS 表示法,以防止您的标签与其他软件使用的标签冲突。

```yml
volumes:
  db-data:
    labels:
      com.example.description: "Database volume"
      com.example.department: "IT/Ops"
      com.example.label-with-empty-value: ""
```

```yml
volumes:
  db-data:
    labels:
      - "com.example.description=Database volume"
      - "com.example.department=IT/Ops"
      - "com.example.label-with-empty-value"
```

Compose 设置 `com.docker.compose.project` 和 `com.docker.compose.volume` 标签。

> [!NOTE]
>
> 此处定义的标签仅适用于命名卷。它们存储在卷资源上,可通过 `docker volume inspect` 查看。它们不适用于绑定挂载,也不会更改挂载语义。

### `name`

`name` 为卷设置自定义名称。name 字段可用于引用包含特殊字符的卷。该名称按原样使用,不会使用堆栈名称作为作用域。

```yml
volumes:
  db-data:
    name: "my-app-data"
```

这使得可以将此查找名称作为 Compose 文件的参数,以便卷的模型 ID 是硬编码的,但平台上的实际卷 ID 在部署期间的运行时设置。

例如,如果 `DATABASE_VOLUME=my_volume_001` 在您的 `.env` 文件中:

```yml
volumes:
  db-data:
    name: ${DATABASE_VOLUME}
```

运行 `docker compose up` 使用名为 `my_volume_001` 的卷。

它还可以与 `external` 属性结合使用。这意味着用于在平台上查找实际卷的名称与用于在 Compose 文件中引用卷的名称是分开设置的:

```yml
volumes:
  db-data:
    external: true
    name: actual-name-of-volume
```
