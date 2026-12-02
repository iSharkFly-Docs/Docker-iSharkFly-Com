---
title: sbx
description: 管理 AI 编程代理沙箱。
---

# sbx

**描述：** 管理 AI 编程代理沙箱。

**用法：** `sbx COMMAND`

## 描述

Docker Sandboxes 为 AI 代理创建隔离的沙箱环境，由 Docker 提供支持。

不带命令运行可启动交互模式，或传入命令使用 CLI 模式。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx attach`](/reference/cli/sbx/attach) | 连接到云沙箱，如果已停止则先启动 |
| [`sbx completion`](/reference/cli/sbx/completion/) | 为指定的 shell 生成自动补全脚本 |
| [`sbx cp`](/reference/cli/sbx/cp) | 在沙箱和主机之间复制文件或目录 |
| [`sbx create`](/reference/cli/sbx/create) | 为代理创建沙箱 |
| [`sbx daemon`](/reference/cli/sbx/daemon/) | 管理 sandboxd 守护进程 |
| [`sbx df`](/reference/cli/sbx/df) | 显示运行时磁盘使用情况 |
| [`sbx diagnose`](/reference/cli/sbx/diagnose) | 诊断 sbx 安装的常见问题 |
| [`sbx env`](/reference/cli/sbx/env/) | **实验性** 从 sbxenv.yaml 文件声明式管理沙箱 |
| [`sbx exec`](/reference/cli/sbx/exec) | 在沙箱内执行命令 |
| [`sbx inspect`](/reference/cli/sbx/inspect) | 显示沙箱的详细信息 |
| [`sbx kit`](/reference/cli/sbx/kit/) | **实验性** 管理工具包制品 |
| [`sbx login`](/reference/cli/sbx/login) | 登录 Docker |
| [`sbx logout`](/reference/cli/sbx/logout) | 停止运行本地沙箱并退出 Docker 登录 |
| [`sbx ls`](/reference/cli/sbx/ls) | 列出沙箱 |
| [`sbx mcp`](/reference/cli/sbx/mcp/) | 管理 MCP 服务器 |
| [`sbx move`](/reference/cli/sbx/move) | 在本地和云之间移动沙箱 |
| [`sbx policy`](/reference/cli/sbx/policy/) | 管理沙箱策略 |
| [`sbx port`](/reference/cli/sbx/port/) | 管理沙箱端口发布 |
| [`sbx prune`](/reference/cli/sbx/prune) | 移除所有已停止的沙箱 |
| [`sbx reset`](/reference/cli/sbx/reset) | 重置所有沙箱并清理状态 |
| [`sbx rm`](/reference/cli/sbx/rm) | 移除一个或多个沙箱 |
| [`sbx run`](/reference/cli/sbx/run) | 在沙箱中运行代理 |
| [`sbx schedule`](/reference/cli/sbx/schedule/) | 管理计划的云沙箱运行（仅限云） |
| [`sbx secret`](/reference/cli/sbx/secret/) | 管理存储的密钥 |
| [`sbx settings`](/reference/cli/sbx/settings/) | 管理 Docker Sandboxes 设置 |
| [`sbx setup`](/reference/cli/sbx/setup/) | **实验性** 检测主机配置并准备 Docker Sandboxes |
| [`sbx skills`](/reference/cli/sbx/skills/) | **实验性** 管理沙箱中可用的技能 |
| [`sbx stop`](/reference/cli/sbx/stop) | 停止一个或多个沙箱但不移除 |
| [`sbx template`](/reference/cli/sbx/template/) | 管理沙箱模板 |
| [`sbx ttl`](/reference/cli/sbx/ttl) | 显示或延长云沙箱的 TTL |
| [`sbx tui`](/reference/cli/sbx/tui) | 打开交互式 TUI 仪表板 |
| [`sbx version`](/reference/cli/sbx/version) | 显示 Docker Sandboxes 版本信息 |
| [`sbx volume`](/reference/cli/sbx/volume/) | 管理持久卷（仅限云） |

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
| `--version` |  | 显示版本信息 |
