---
title: sbx port unpublish
description: 取消发布端口
---

# sbx port unpublish

**描述：** 取消发布端口

**用法：** `sbx port unpublish SANDBOX SPEC... [flags]`

## 描述

从主机取消发布沙箱端口。

SPEC 是 [[HOST_IP:]HOST_PORT:]SANDBOX_PORT[/PROTOCOL]。
如果省略 HOST_IP，端口将绑定在回环地址上，根据 PROTOCOL 和沙箱的地址族展开：tcp/udp 同时绑定 127.0.0.1 和 ::1（如果沙箱仅支持 IPv4 则只绑定 127.0.0.1）；tcp4/udp4 只绑定 127.0.0.1；tcp6/udp6 只绑定 ::1。
支持的协议：tcp、tcp4、tcp6、udp、udp4、udp6。

在取消发布时不指定 HOST_PORT，将从每个主机端口移除匹配 HOST_IP 和 PROTOCOL 的映射。

在取消发布时不指定 PROTOCOL，映射将被移除，无论它是以相同默认值还是作为双栈 tcp 发布的。指定协议以移除 tcp6 或 udp 映射；任何保留的内容都会被报告。

使用 --cloud：
从由 ID（sbx_*）或名称指定的云沙箱移除暴露端口。

SPEC 是单独的沙箱端口号或带 /tcp 后缀；UDP 和主机绑定被拒绝。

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
# 取消发布端口
sbx port unpublish my-sandbox 3000:8080

# 从每个主机端口取消发布沙箱端口
sbx port unpublish my-sandbox 8080

# 从云沙箱移除暴露端口
sbx --cloud port unpublish sbx_abc123 8080
```
