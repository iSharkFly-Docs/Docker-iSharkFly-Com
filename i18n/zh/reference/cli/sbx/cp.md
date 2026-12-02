---
title: sbx cp
description: 在沙箱和主机之间复制文件或目录
---

# sbx cp

**描述：** 在沙箱和主机之间复制文件或目录

**用法：** `sbx cp SRC DST [flags]`

## 描述

SRC 或 DST 必须有一个是沙箱路径，写作 SANDBOX:PATH。
另一个必须是本地路径。不支持在两个沙箱之间复制。使用 --cloud 时，SANDBOX 是来自 "sbx --cloud ls" 的 ID（sbx_*）或名称。
云传输使用 Docker Sandboxes Cloud 文件 API 而非 sandboxd。

云复制传输文件，而非符号链接或空目录。作为 SRC 传递的符号链接在上传时总是被跟随。上传目录中的链接会被跳过，除非设置了 --follow-link。下载时，仅当 SRC 命名指向文件的符号链接时，--follow-link 才跟随 SRC。即使使用 --follow-link，下载目录时也会跳过符号链接。

云复制不保留权限或时间戳。下载程序后需设置可执行权限。

沙箱路径必须是绝对路径，例如 SANDBOX:/workspace/config.json。
它不是相对于沙箱工作目录的相对路径。

复制目录时，目录本身被放置在目标位置。
如果目标路径不存在则创建它；如果目标路径已存在为目录，则源被放置在其中。

对于工作区目录或其他挂载到沙箱的主机目录中的本地路径，sbx cp 拒绝逃逸这些目录的符号链接，即使使用 --follow-link 也是如此，包括通过符号链接、连接点或替换驱动器到达目录的情况。

对于本地沙箱，从 Linux 或 macOS 复制到沙箱的文件保留其源数字 UID、GID 和权限。从 Windows 复制的文件归 root 所有并标记为可执行。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-L`, `--follow-link` |  | 跟随源路径中的符号链接（云：不跟随下载目录中的链接） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 从主机复制文件到沙箱
sbx cp ./config.json my-sandbox:/home/user/

# 从沙箱复制文件到主机
sbx cp my-sandbox:/home/user/output.log ./

# 复制目录
sbx cp ./src/ my-sandbox:/home/user/src

# 与云沙箱之间复制
sbx --cloud cp ./config.json sbx_abc:/workspace/config.json
sbx --cloud cp sbx_abc:/workspace/out.log ./
```
