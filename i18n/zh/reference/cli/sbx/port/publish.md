---
title: sbx port publish
description: 发布端口
---

# sbx port publish

**描述：** 发布端口

**用法：** `sbx port publish SANDBOX SPEC... [flags]`

## 描述

将沙箱端口发布到主机。

发布本地端口会在创建主机绑定之前启动已停止的沙箱。除非沙箱是分离的（例如，使用 sbx run -d 启动）或另一个命令（如 sbx exec）仍然连接，否则它会在命令退出后不久停止，其已发布端口将停止转发直到下次启动。SPEC 是 [[HOST_IP:]HOST_PORT:]SANDBOX_PORT[/PROTOCOL]。
如果省略 HOST_IP，端口将绑定在回环地址上，根据 PROTOCOL 和沙箱的地址族展开：tcp/udp 同时绑定 127.0.0.1 和 ::1（如果沙箱仅支持 IPv4 则只绑定 127.0.0.1）；tcp4/udp4 只绑定 127.0.0.1；tcp6/udp6 只绑定 ::1。
支持的协议：tcp、tcp4、tcp6、udp、udp4、udp6。

在发布时不指定 HOST_PORT，将自动分配临时端口。

在发布时不指定 PROTOCOL，使用 tcp4 — 因此仅监听 IPv4 的沙箱服务可访问，主机客户端无需避开 ::1 — 或当 HOST_IP 是 IPv6 地址时使用 tcp6。显式发布 tcp 以同时绑定两个地址族。

使用 --cloud：
暴露由 ID（sbx_*）或名称指定的云沙箱的端口。

SPEC 是单独的沙箱端口号或带 /tcp 后缀；UDP 和主机绑定被拒绝。
云控制平面为每个暴露端口分配一个可公开访问的 URL。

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
# 将沙箱端口 8080 发布到临时主机端口
sbx port publish my-sandbox 8080

# 发布时指定主机端口
sbx port publish my-sandbox 3000:8080

# 一次发布多个端口
sbx port publish my-sandbox 8080 9090/udp

# 在云沙箱上暴露端口 8080
sbx --cloud port publish sbx_abc123 8080
```
