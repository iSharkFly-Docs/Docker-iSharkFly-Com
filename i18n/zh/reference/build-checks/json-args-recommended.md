---
title: JSONArgsRecommended
description: 建议为 ENTRYPOINT/CMD 使用 JSON 参数,以防止与操作系统信号相关的意外行为
---

# JSONArgsRecommended

## 输出

```text
JSON arguments recommended for ENTRYPOINT/CMD to prevent unintended behavior related to OS signals
```

## 描述

`ENTRYPOINT` 和 `CMD` 指令都支持两种不同的参数语法:

- Shell 形式: `CMD my-cmd start`
- Exec 形式: `CMD ["my-cmd", "start"]`

当您使用 shell 形式时,可执行文件作为 shell 的子进程运行,不会传递信号。这意味着在容器中运行的程序无法检测到像 `SIGTERM` 和 `SIGKILL` 这样的操作系统信号并正确响应它们。

## 示例

❌ 错误: `ENTRYPOINT` 命令不接收操作系统信号。

```dockerfile
FROM alpine
ENTRYPOINT my-program start
# entrypoint becomes: /bin/sh -c my-program start
```

为确保可执行文件可以接收操作系统信号,请对 `CMD` 和 `ENTRYPOINT` 使用 exec 形式,这让您可以将可执行文件作为容器中的主进程(`PID 1`)运行,避免 shell 父进程。

✅ 正确: `ENTRYPOINT` 接收操作系统信号。

```dockerfile
FROM alpine
ENTRYPOINT ["my-program", "start"]
# entrypoint becomes: my-program start
```

请注意,将程序作为 PID 1 运行意味着程序现在具有 Linux 中与 PID 1 相关的特殊职责和行为,例如回收子进程。

### 变通方法

有时您可能仍然希望在 shell 下运行容器。
当使用 exec 形式时,shell 功能如变量扩展、管道(`|`)和命令链接(`&&`、`||`、`;`)不可用。要使用这些功能,您需要使用 shell 形式。

以下是一些可以实现的方法。请注意,这仍然意味着可执行文件作为 shell 的子进程运行。

#### 创建包装脚本

您可以创建一个包装启动命令的入口点脚本,并使用 JSON 格式的 `ENTRYPOINT` 命令执行该脚本。

✅ 正确: `ENTRYPOINT` 使用 JSON 格式。

```dockerfile
FROM alpine
RUN apk add bash
COPY --chmod=755 <<EOT /entrypoint.sh
#!/usr/bin/env bash
set -e
my-background-process &
my-program start
EOT
ENTRYPOINT ["/entrypoint.sh"]
```

#### 显式指定 shell

您可以使用 [`SHELL`](/reference/dockerfile#shell) Dockerfile 指令显式指定要使用的 shell。这将抑制警告,因为设置 `SHELL` 指令表明使用 shell 形式是有意识的决定。

✅ 正确: 显式定义了 shell。

```dockerfile
FROM alpine
RUN apk add bash
SHELL ["/bin/bash", "-c"]
ENTRYPOINT echo "hello world"
```
