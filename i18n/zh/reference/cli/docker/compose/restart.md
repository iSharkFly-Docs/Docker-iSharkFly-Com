---
title: docker compose restart
description: 重启服务容器
---

# docker compose restart

**描述：** 重启服务容器

**用法：** `docker compose restart [OPTIONS] [SERVICE...]`

## 描述

重启所有已停止和运行中的服务，或仅重启指定的服务。

如果您对 `compose.yml` 配置进行了更改，这些更改在运行此命令后不会反映出来。
例如，环境变量的更改（在容器构建后但在容器命令执行前添加）不会在重启后更新。

如果您想配置服务的重启策略，请参阅
[restart](https://github.com/compose-spec/compose-spec/blob/main/spec.md#restart)
或 [restart_policy](https://github.com/compose-spec/compose-spec/blob/main/deploy.md#restart_policy)。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--no-deps` |  | 不重启依赖服务 |
| `-t`, `--timeout` |  | 以秒为单位指定关闭超时时间 |
