---
title: 在 Compose 中使用生命周期钩子
description: 了解如何使用 Docker Compose 生命周期钩子,如 pre_start、post_start 和 pre_stop 来自定义容器行为。
---

# 在 Compose 中使用生命周期钩子

> **需要:** Docker Compose [2.30.0](https://github.com/docker/compose/releases/tag/v2.30.0) 及更高版本

## 服务生命周期钩子

当 Docker Compose 运行一个容器时,它使用两个元素 [ENTRYPOINT 和 COMMAND](/engine/containers/run#default-command-and-options) 来管理容器启动和停止时发生的事情。

然而,有时使用生命周期钩子分别处理这些任务会更容易——钩子是在容器启动后或停止前立即运行的命令。

生命周期钩子特别有用,因为它们可以拥有特殊权限(比如以 root 用户身份运行),即使容器本身为了安全而以较低权限运行。这意味着某些需要更高权限的任务可以在不损害容器整体安全性的情况下完成。

### 启动后钩子

启动后钩子是在容器启动后运行的命令,但它们具体何时执行没有固定的时间。钩子的执行时机不能保证在容器的 `entrypoint` 执行期间。

因为钩子和容器的 entrypoint 之间没有顺序保证,启动后钩子最适合那些不需要在应用程序开始运行之前完成的任务,例如将容器注册到外部系统。

在下面的示例中,容器启动后,一个 root 级别的钩子将服务注册到内部服务注册表。应用程序不依赖注册在开始处理请求之前完成。

```yaml
services:
  app:
    image: backend
    user: 1001
    post_start:
      - command: /opt/scripts/register-service.sh
        user: root
```

### 停止前钩子

停止前钩子是在容器被特定命令停止之前运行的命令(比如 `docker compose down` 或手动使用 `Ctrl+C` 停止)。如果容器自己停止或突然被杀死,这些钩子不会运行。

因为停止前钩子在停止信号发送到容器之前运行,它适合必须在应用程序仍在完全运行时完成的操作。

在下面的示例中,钩子在容器接收到停止信号之前备份数据文件。

```yaml
services:
  app:
    image: backend
    volumes:
      - data:/data
    pre_stop:
      - command: cp /data/app.db /data/app.db.bak

volumes:
  data: {} # 使用 root 所有权创建 Docker 卷
```

## 参考信息

- [`post_start`](/reference/compose-file/services#post_start)
- [`pre_stop`](/reference/compose-file/services#pre_stop)
