---
title: sbx policy deny network
description: 拒绝网络访问指定主机
---

# sbx policy deny network

**描述：** 拒绝网络访问指定主机

**用法：** `sbx policy deny network [--sandbox SANDBOX] RESOURCES [flags]`

## 描述

阻止沙箱网络访问指定的主机。

RESOURCES 采用与 "sbx policy allow network" 相同的形式：精确域名、通配符子域名、IP 地址和 CIDR 前缀，带可选端口后缀。规则默认应用于 TCP 和 UDP；使用 --protocol 将规则限制为一种传输。

拒绝规则优先于同一主机名或 CIDR 的允许规则。对允许的主机名的直接连接也会根据其解析 IP 地址的 CIDR 规则进行检查，任一拒绝都优先。通过解析主机名的上游代理的连接仅按主机名检查。

规则默认全局应用于所有沙箱。使用 --sandbox 将规则添加到范围限定于单个沙箱的策略 "local"。

没有 --cloud 时，当同一范围已对同一资源在任何相同协议上持有相反决策时（对于 HTTP 规则，相同的方法、路径和查询约束），规则会被拒绝，不会添加任何内容。首先使用 "sbx policy rm network --id RULE_ID" 移除现有规则，如果规则是沙箱范围的，请添加 --sandbox SANDBOX。不同范围内的规则，如全局允许和沙箱范围的拒绝，可以共存，拒绝规则优先。来自您组织策略的规则从不会导致此拒绝。使用 --cloud 时，新规则会替换同一范围内的相反规则。

使用 --method 为规则指定 HTTP 方法。它接受以逗号分隔的 HTTP 方法或 ANY；--path 默认为 /**。重复 --query name=value 以要求查询参数。

HTTP 路径、查询参数名称和查询值匹配不区分 ASCII 字母大小写。例如，/API/** 匹配 /api/items，Tag=PROD 匹配 tag=prod。

使用 --cloud：
阻止云沙箱网络访问指定的主机。

同一范围内匹配的允许条目会被拒绝条目替换。

RESOURCES 是以逗号分隔的网络模式列表，如 api.example.com、*.example.com、10.0.0.0/8 或 api.example.com:443。不支持传输协议选择器。

规则默认应用于账户。使用 --sandbox 加沙箱名称或 ID 更改一个沙箱的策略。使用 "sbx --cloud policy ls" 列出规则。

使用 --method 添加 HTTP 规则；--path 默认为 /**，--query name=value 要求查询参数。HTTP 规则应用于一个沙箱，因此需要 --sandbox，未启用它们的云部署会拒绝它们。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--method` |  | 将规则限制为这些 HTTP 方法（以逗号分隔）；使用 ANY 匹配所有方法 |
| `--path` |  | 将规则限制为此 HTTP 路径通配（例如 /repos/**）；默认为 /** |
| `--protocol` |  | 网络协议：tcp 或 udp；重复或以逗号分隔表示两者（默认 tcp,udp） |
| `--query` |  | 要求 HTTP 查询参数（name=value 模式）；可重复 |
| `--sandbox` |  | 将规则限定于特定沙箱（默认：所有沙箱） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 阻止访问主机（所有沙箱）
sbx policy deny network ads.example.com

# 仅为特定沙箱阻止主机
sbx policy deny network --sandbox my-sandbox ads.example.com

# 阻止所有出站流量，TCP 和 UDP
sbx policy deny network "**"

# 仅阻止到主机的 UDP
sbx policy deny network --protocol udp media.example.com

# 阻止 POST 请求到某路径
sbx policy deny network api.example.com --method POST --path '/admin/**'

# 在账户策略中阻止主机
sbx --cloud policy deny network ads.example.com

# 为一个沙箱阻止主机
sbx --cloud policy deny network --sandbox my-sandbox ads.example.com

# 为一个沙箱阻止 POST 请求到某路径
sbx --cloud policy deny network --sandbox my-sandbox --method POST --path '/admin/**' api.example.com
```
