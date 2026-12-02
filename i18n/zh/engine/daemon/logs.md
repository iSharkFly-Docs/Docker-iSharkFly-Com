---
title: 读取守护进程日志
description: 如何读取 Docker 守护进程日志以及使用 SIGUSR1 强制生成堆栈跟踪用于调试
---

# 读取守护进程日志

守护进程日志可以帮助你诊断问题。日志可能保存在几个位置之一，
具体取决于操作系统配置和使用的日志子系统：

| 操作系统                 | 位置                                                                                                       |
| :----------------------- | :-------------------------------------------------------------------------------------------------------- |
| Linux                    | 使用命令 `journalctl -xu docker.service`（或读取 `/var/log/syslog` 或 `/var/log/messages`，取决于你的 Linux 发行版） |
| macOS (Docker Desktop)   | `~/Library/Containers/com.docker.docker/Data/log/vm/init.log`                                             |
| Windows (WSL2)           | `%LOCALAPPDATA%\Docker\log\vm\init.log`                                                                   |
| Windows (Windows 容器)   | 日志在 Windows 事件日志中                                                                                   |

在 macOS 和 Windows (WSL2) 上，Docker Desktop 将守护进程日志（`dockerd`、`containerd` 和其他 VM 服务）
以 JSON 格式写入单个多路复用的 `init.log` 文件。每行包含一个 `"component"` 字段来标识服务。
要跟踪日志，打开终端并使用带有 `-f` 标志的 `tail` 命令。日志会打印直到你使用 `CTRL+c` 终止命令：

```console
$ tail -f ~/Library/Containers/com.docker.docker/Data/log/vm/init.log
{"component":"dockerd","level":"debug","msg":"attach: stdout: begin","time":"2021-07-28T10:21:21.497642089Z"}
{"component":"dockerd","level":"debug","msg":"attach: stderr: begin","time":"2021-07-28T10:21:21.497714291Z"}
...
^C
```

要仅过滤 `dockerd` 输出：

```console
$ grep '"component":"dockerd"' ~/Library/Containers/com.docker.docker/Data/log/vm/init.log
```

## 启用调试

有两种方法可以启用调试。推荐的方法是在 `daemon.json` 文件中将 `debug` 键设置为 `true`。
此方法适用于每个 Docker 平台。

1. 编辑 `daemon.json` 文件，通常位于 `/etc/docker/`。如果该文件不存在，你可能需要创建它。
   在 macOS 或 Windows 上，不要直接编辑文件。而是通过 Docker Desktop 设置编辑文件。

2. 如果文件为空，添加以下内容：

   ```json
   {
     "debug": true
   }
   ```

   如果文件已经包含 JSON，只需添加键 `"debug": true`，
   如果它不是右大括号之前的最后一行，请注意在行尾添加逗号。
   还要验证如果设置了 `log-level` 键，它被设置为 `info` 或 `debug`。
   `info` 是默认值，可能的值是 `debug`、`info`、`warn`、`error`、`fatal`。

3. 向守护进程发送 `HUP` 信号以使其重新加载配置。
   在 Linux 主机上，使用以下命令。

   ```console
   $ sudo kill -SIGHUP $(pidof dockerd)
   ```

   在 Windows 主机上，重启 Docker。

除了遵循此过程外，你还可以停止 Docker 守护进程并使用调试标志 `-D` 手动重启它。
但是，这可能导致 Docker 以与主机的启动脚本创建的环境不同的环境重启，
这可能会使调试更加困难。

## 强制记录堆栈跟踪

如果守护进程无响应，你可以通过向守护进程发送 `SIGUSR1` 信号来强制记录完整的堆栈跟踪。

- **Linux**:

  ```console
  $ sudo kill -SIGUSR1 $(pidof dockerd)
  ```

- **Windows Server**:

  下载 [docker-signal](https://github.com/moby/docker-signal)。

  获取 dockerd 的进程 ID `Get-Process dockerd`。

  使用标志 `--pid=<守护进程的 PID>` 运行可执行文件。

这会强制记录堆栈跟踪，但不会停止守护进程。守护进程日志显示堆栈跟踪或包含堆栈跟踪的文件路径
（如果它被记录到文件中）。

守护进程在处理 `SIGUSR1` 信号并将堆栈跟踪转储到日志后继续运行。
堆栈跟踪可用于确定守护进程内所有 goroutine 和线程的状态。

## 查看堆栈跟踪

可以使用以下方法之一查看 Docker 守护进程日志：

- 在使用 `systemctl` 的 Linux 系统上运行 `journalctl -u docker.service`
- 在较旧的 Linux 系统上使用 `/var/log/messages`、`/var/log/daemon.log` 或 `/var/log/docker.log`

> [!NOTE]
>
> 无法在 Mac 的 Docker Desktop 或 Windows 的 Docker Desktop 上手动生成堆栈跟踪。
> 但是，你可以点击 Docker 任务栏图标并选择 **Troubleshoot** 来向 Docker 发送信息（如果遇到问题）。

在 Docker 日志中查找类似以下的消息：

```text
...goroutine stacks written to /var/run/docker/goroutine-stacks-2017-06-02T193336z.log
```

Docker 保存这些堆栈跟踪和转储的位置取决于你的操作系统和配置。
你有时可以直接从堆栈跟踪和转储中获得有用的诊断信息。
否则，你可以将此信息提供给 Docker 以帮助诊断问题。
