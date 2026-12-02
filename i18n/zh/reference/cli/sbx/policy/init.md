---
title: sbx policy init
description: 初始化全局网络策略
---

# sbx policy init

**描述：** 初始化全局网络策略

**用法：** `sbx policy init allow-all|balanced|deny-all [flags]`

## 描述

在启动沙箱或添加自定义规则之前初始化全局网络策略。每个沙箱的规则应用在此策略之上。

选择策略：

- allow-all：允许所有出站网络流量。
- balanced：允许典型的开发流量，包括 AI 服务和包注册表。
- deny-all：阻止所有出站网络流量。

初始化后，使用 sbx policy allow/deny/rm 更改规则。初始化是一次性设置。使用 sbx policy reset 清除所有策略并重新开始。

使用 --cloud：
设置云策略的默认网络模式。

没有一次性设置：init 为账户设置默认模式，或使用 --sandbox 为一个沙箱设置，保留现有的允许和拒绝规则，并可以再次运行。balanced 是 deny-all 加上添加到范围的 balanced 允许列表。首先使用 "sbx --cloud policy reset" 清除规则。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--sandbox` |  | 针对单个云沙箱的策略（仅限云） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 使用 balanced 策略初始化 — 推荐
sbx policy init balanced

# 允许所有流量
sbx policy init allow-all

# 阻止所有内容，然后允许特定站点
sbx policy init deny-all
sbx policy allow network api.example.com:443

# 将账户默认设置为 balanced
sbx --cloud policy init balanced

# 为一个沙箱阻止所有内容，保留其允许规则
sbx --cloud policy init deny-all --sandbox my-sandbox
```
