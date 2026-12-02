---
title: sbx settings set
description: 设置设置覆盖
---

# sbx settings set

**描述：** 设置设置覆盖

**用法：** `sbx settings set KEY VALUE [flags]`

## 描述

为设置设置用户覆盖。值根据设置的类型解析：bool（true 或 false）、int、float、string 或原始 JSON。

管理员约束适用；冲突的值会被拒绝。环境变量优先于用户覆盖。

大多数更改在约五秒内生效。此命令会报告何时需要重启守护进程。

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 通过上游代理路由沙箱、守护进程和 CLI 出站流量
sbx settings set proxy http://proxy.example.com:3128

# 通过注册表镜像拉取模板和工具包镜像
sbx settings set platform.images.registryMirror artifactory.corp/docker-remote
```
