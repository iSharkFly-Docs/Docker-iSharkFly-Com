---
title: docker pass run
description: 运行命令并解析 `se://` 环境引用。
---

# docker pass run

**描述：** 运行命令并解析 `se://` 环境引用。

**用法：** `docker pass run -- CMD [ARGS...] [flags]`

> [!NOTE]
> **实验性功能**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间发生更改而不发出警告，或者可能在未来版本中完全删除。

## 描述

扫描当前环境（以及任何 `--env-file` 输入）中值恰好为 `se://<ID|pattern>` 的变量。每个引用通过 secrets-engine 守护进程解析，解析后的值将传递给子进程。子进程继承 stdin、stdout 和 stderr。

需要 secrets-engine 守护进程（Docker Desktop）正在运行。

如果任何引用无法解析，命令将在启动子进程之前失败并以非零状态退出。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--env-file` |  | 从 dotenv 格式的文件中读取环境变量。可重复使用；后面的文件会覆盖前面的文件和进程环境。 |

## 示例

### 运行环境中包含一个密钥的命令

```console
$ SE_TOKEN=se://gh-token docker pass run -- gh repo list
```

### 多个引用

```console
$ DB_PASSWORD=se://myapp/postgres/password API_KEY=se://myapp/anthropic/api-key docker pass run -- ./my-binary
```

### 从 dotenv 文件解析引用

```console
$ docker pass run --env-file .env -- ./my-binary
```

### 多个文件（后面的覆盖前面的；文件覆盖进程环境）

```console
$ docker pass run --env-file .env --env-file .env.local -- ./my-binary
```
