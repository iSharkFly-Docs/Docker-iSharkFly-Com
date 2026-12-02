---
title: sbx stop
description: 停止一个或多个沙箱但不移除
---

# sbx stop

**描述：** 停止一个或多个沙箱但不移除

**用法：** `sbx stop SANDBOX... [flags]`

## 描述

停止一个或多个运行中的沙箱但不移除它们。使用 --cloud 时，传入来自 "sbx --cloud ls" 的沙箱 ID（sbx_*）或名称。

已停止的沙箱保留其状态，可以使用 "sbx run" 重新启动。

使用 --cloud 时，stop 会就地暂停每个沙箱：其完整状态（内存 + 磁盘）被保留，主机被释放，沙箱保留其 ID。Stop 在请求被接受后返回。使用 "sbx --cloud ls" 观察沙箱达到停止状态。
使用 "sbx --cloud attach SANDBOX" 重新启动它 - 相同的 ID - 或使用 "sbx --cloud run AGENT --name NAME"（也可以使用 --detach 进行非交互式），或再次运行其代理并从提示中选择它。

Stop 不会创建模板，也不会删除沙箱。要从运行中的沙箱捕获持久、可共享的模板，请改用 "sbx --cloud template save SANDBOX TAG"（这会让沙箱保持运行）。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx stop my-sandbox

# 一次停止多个
sbx stop one two
```
