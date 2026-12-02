---
title: sbx login
description: 登录 Docker
---

# sbx login

**描述：** 登录 Docker

**用法：** `sbx login [flags]`

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--password-stdin` |  | 从 stdin 读取密码或访问令牌 |
| `--username` |  | 非交互式登录的 Docker 用户名 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx login

# 非交互式登录，用于 CI
echo "$DOCKER_PAT" | sbx login --username me --password-stdin
```
