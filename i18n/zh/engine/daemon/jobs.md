---
title: 在 Docker Engine 中管理作业
description: 在 Docker Engine 中启用实验性作业扩展，以便 Docker Compose 可以运行一次性和 cron 计划的作业。
---

# 在 Docker Engine 中管理作业

> **可用性：** 实验性功能  
> **要求：** Docker Engine 29.10.0 及更高版本

作业是 Docker 守护进程按需或按 cron 计划运行的一次性工作负载。
守护进程保留每次执行的记录，因此你可以在容器消失后检查备份或迁移是否成功。
由于守护进程自己评估计划，计划作业在没有客户端连接时也会继续运行。

你可以使用 Compose 文件中的顶级 [`jobs`](/reference/compose-file/jobs) 元素来声明作业。
当你运行 `docker compose up` 时，Docker Compose 会向守护进程注册计划作业，
当你运行 `docker compose run` 时创建手动作业。

本页面介绍如何启用作业扩展。要在 Compose 文件中声明作业，
请参见[在 Compose 中运行作业](/compose/how-tos/jobs)。

> [!IMPORTANT]
>
> 作业是实验性的。作业的行为可能会在版本之间发生变化。
>
> 作业需要 Docker Engine [29.10.0](/engine/release-notes/29#29100) 或更高版本（API 版本 1.57）。
> Docker Engine 将作业作为默认关闭的扩展提供。在你[启用它](#turn-on-the-jobs-extension)之前，
> `docker compose up`、`create` 和 `start` 会拒绝声明计划作业的项目。

## 启用作业扩展 {#turn-on-the-jobs-extension}

> [!WARNING]
>
> 守护进程在它监听的每个地址上通过 gRPC 提供作业 API，包括 TCP 和 TLS。
> 授权插件仅评估对 HTTP API 的请求，因此它们不适用于作业。
> 如果你依赖授权插件，在启用扩展之前请考虑这一点。

作业扩展的 ID 是 `org.mobyproject.jobs.v0`。通过将 ID 传递给 `dockerd` 来启用它：

```console
$ dockerd --extension-enable org.mobyproject.jobs.v0
```

或将其添加到 [`daemon.json` 文件](/engine/daemon/#configuration-file)中的 `extensions.enable` 列表：

```json
{
  "extensions": {
    "enable": ["org.mobyproject.jobs.v0"]
  }
}
```

更改列表后重启守护进程。

要检查扩展是否已启用，在声明计划作业的项目中运行 `docker compose up` 或 `docker compose create`。
如果扩展关闭，命令会失败并显示错误消息，说明计划作业需要作业扩展。

## 关闭扩展时会发生什么

关闭扩展时，Docker Compose 的行为如下：

- `docker compose up`、`create` 和 `start` 仅拒绝声明计划作业的项目。
  仅包含手动作业的项目正常启动。
- `docker compose run <job>` 会退回到将作业作为一次性服务运行并打印警告。
  Docker Engine 不会为其保留运行记录。
- `docker compose down` 忽略作业。

## 作业如何工作

作业是带有触发器的容器定义。触发器可以是手动的，意味着作业仅在你请求时运行，
或者是 cron 计划。

作业的每次执行都是一次运行。运行开始时为 `pending`，移动到 `running`，
并以 `succeeded`、`failed`、`timed_out` 或 `cancelled` 结束。
守护进程在创建容器之前写入运行记录。记录（包括退出码）在容器移除和守护进程重启后仍然保留。

使用相同的名称和定义再次注册作业不会改变任何内容。要更改作业，请删除它并再次注册。

重启后，守护进程恢复跟踪正在进行的运行并安排下一次运行。
每个计划的 `missed_fires` 设置决定守护进程是否运行在其停止期间到期的作业。
有关计划设置，请参见 [Compose 文件参考](/reference/compose-file/jobs#schedule)。

默认情况下，守护进程为每个作业保留最多 10,000 条运行记录，并首先删除最旧的已完成运行。

运行容器带有标签 `com.docker.job.id` 和 `com.docker.job.run-id`。
使用它们通过标准容器命令查找作业容器：

```console
$ docker ps --all --filter label=com.docker.job.id
```
