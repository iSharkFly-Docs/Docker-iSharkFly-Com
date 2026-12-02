---
title: docker stack config
description: 在进行合并和插值后输出最终的配置文件
---

# docker stack config

**描述：** 在进行合并和插值后输出最终的配置文件

**用法：** `docker stack config [OPTIONS]`

**编排器：** Swarm

## 描述

在对输入的 Compose 文件进行合并和插值后，输出最终的 Compose 文件。


## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-c`, `--compose-file` |  | Compose 文件的路径，或使用 `-` 从标准输入读取 |
| `--skip-interpolation` |  | 跳过插值并仅输出合并的配置 |

## 示例

以下命令输出两个 Compose 文件的合并和插值结果。

```console
$ docker stack config --compose-file docker-compose.yml --compose-file docker-compose.prod.yml
```

Compose 文件也可以通过 `--compose-file -` 作为标准输入提供：

```console
$ cat docker-compose.yml | docker stack config --compose-file -
```

### 跳过插值

在某些情况下，跳过环境变量的插值可能很有用。例如，当您希望将此命令的输出通过管道传回 `stack deploy` 时。

如果您在 Web 服务器的环境变量中有用于重定向路由的正则表达式，您将使用两个 `$` 符号来防止 `stack deploy` 插值 `${1}`。

```yaml
  service: webserver
  environment:
    REDIRECT_REGEX=http://host/redirect/$${1}
```

通过插值，`stack config` 命令将用 `REDIRECT_REGEX=http://host/redirect/${1}` 替换 Compose 文件中的环境变量，但当将其通过管道传回 `stack deploy` 命令时，它将再次被插值并导致未定义的行为。这就是为什么在将输出通过管道传回 `stack deploy` 时应始终首选 `--skip-interpolation` 选项。

```console
$ docker stack config --compose-file web.yml --compose-file web.prod.yml --skip-interpolation | docker stack deploy --compose-file -
```
