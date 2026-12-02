---
title: sbx exec
description: 在沙箱内执行命令
---

# sbx exec

**描述：** 在沙箱内执行命令

**用法：** `sbx exec [flags] SANDBOX COMMAND [ARG...]`

## 描述

在沙箱中执行命令。如果沙箱已停止，会先启动它。或者 - 使用 --cloud - 来自 "sbx --cloud ls" 的云沙箱 ID（sbx_*）或名称。--user 和 --no-progress 不支持与 --cloud 一起使用。
Exec 会话无法分离；不支持 --detach-keys。

退出状态是命令的退出状态。如果 sbx 无法运行命令（例如沙箱不存在），则退出 125。缺少的命令退出 127，除非云后端将其报告为错误而非状态，这将退出 125。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `-e`, `--env` |  | 设置环境变量 |
| `--env-file` |  | 读取环境变量文件 |
| `-i`, `--interactive` |  | 即使未连接也保持 STDIN 打开 |
| `--no-progress` |  | 抑制进度输出 |
| `-t`, `--tty` |  | 分配伪 TTY |
| `-u`, `--user` |  | 用户名或 UID（格式：<name\|uid>[:<group\|gid>]） |
| `-w`, `--workdir` |  | 容器内的工作目录 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 在沙箱内打开 shell
sbx exec -it my-sandbox bash

# 以 root 身份运行
sbx exec -u root my-sandbox apt-get update

# 云：通过 ID 或名称在云沙箱中运行命令
sbx --cloud exec -it sbx_abc123 bash
sbx --cloud exec -it claude/my-sandbox bash
```
