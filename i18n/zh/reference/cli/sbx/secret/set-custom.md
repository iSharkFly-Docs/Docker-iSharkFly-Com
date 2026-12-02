---
title: sbx secret set-custom
description: 创建或更新自定义密钥
---

# sbx secret set-custom

**描述：** 创建或更新自定义密钥

**用法：** `sbx secret set-custom [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在进行测试和反馈，因为其功能或设计可能在版本之间发生变化而不发出警告，或者可能在将来的版本中完全删除。

## 描述

为 sbx 未内置的服务创建或更新自定义密钥。

自定义密钥通过占位符工作：沙箱看到占位符值而非真实密钥。当沙箱向目标主机发出出站请求时，代理在 --header 命名的请求头中用真实密钥替换占位符，而不在其他头中 — 密钥从不直接进入沙箱。没有 --header 时，代理使用 secret.custom.defaultHeaders 设置命名的头：默认 Authorization、X-Api-Key、Api-Key、X-Auth-Token、Private-Token、X-Goog-Api-Key 和 DD-API-KEY。当您的服务读取的头不是这些之一时，请命名该头。要更改已存储密钥的头，只需给出 --placeholder 和 --header（以及沙箱密钥的 --sandbox）：其主机、值和其他设置保持不变。再次设置密钥而不带 --header 会保留它已有的头。

--host 接受精确主机、IP 地址或通配符模式。重复 --host 以用一个密钥覆盖多个不相关的域。"*" 匹配单个标签，"**" 匹配任意数量的标签。例如 "*.example.com" 用一个条目覆盖 "cli.example.com" 和 "ide.example.com"。

自定义密钥默认全局应用。使用 --sandbox 将一个限定于特定沙箱。

没有 --placeholder 时，sbx 更新在同一范围内具有相同主机和环境变量的单个本地密钥，保留其占位符。主机顺序无关紧要。如果没有匹配的映射，sbx 创建一个密钥。如果多个映射匹配，使用 --placeholder 选择一个。

使用显式 --placeholder 更改映射，或 --placeholder 'sbx-cs-{rand}' 为同一主机创建另一个凭据。每个非空 --env 名称在其范围内必须保持唯一。

命令密钥在验证和刷新期间从主机上的全新临时目录运行。主机临时目录必须是绝对路径，并且必须在可写沙箱挂载之外。相对引用如 ./helper 或 cat token 不再相对于项目或守护进程工作目录解析。在共享工作空间之外使用绝对助手路径。sbx 不会复制助手、检查其依赖项或限制其执行。助手及其加载的任何代码或配置必须保持在可写沙箱挂载之外。进入共享工作空间的显式路径和暴露主机配置或主机临时目录的广泛挂载仍然不安全，包括稍后添加到运行中沙箱的挂载。

使用 --cloud：
为精确 DNS 名称创建或更新云密钥。需要 --host；不支持 IP 地址和通配符。代理在对这些主机的请求上设置 --header。使用 --sandbox 将密钥限制为一个沙箱。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--command` |  | 使用命令的标准输出作为密钥值 |
| `--env` |  | 在沙箱中将此环境变量设置为占位符值 |
| `--format` |  | 值如何填充头，带一个 %s；省略 --header 时默认 "Bearer %s"（使用 --cloud） |
| `--header` |  | 代理放置密钥的请求头；可重复。默认：secret.custom.defaultHeaders 设置的头。使用 --cloud，它设置的一个头；默认 Authorization |
| `--host` |  | 主机、IP 或通配符模式（例如 *.example.com）；可重复；使用 --cloud，仅精确 DNS 名称 |
| `--name` |  | 密钥名称；默认从第一个 --host 派生（使用 --cloud） |
| `--no-verify` |  | 存储时跳过检查 --ref 或 --command 源 |
| `--placeholder` |  | 本地或云密钥的占位符或 {rand} 模板；本地省略时匹配主机和环境变量或创建密钥 |
| `--ref` |  | 使用 1Password op:// 引用或 AWS Secrets Manager ARN 作为密钥源 |
| `--refresh` |  | 密钥刷新策略：按需（默认）或在持续时间后 |
| `--sandbox` |  | 将密钥限定于一个沙箱（默认：所有沙箱） |
| `--show-error` |  | 如果初始检查失败则显示解析器标准错误（可能包含密钥） |
| `-t`, `--token` |  | 密钥值（不太安全：在 shell 历史中可见） |
| `--value` |  | 密钥值（不太安全：在 shell 历史中可见） |
| `--value-stdin` |  | 从标准输入读取密钥值 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 创建全局自定义密钥。唯一占位符自动生成。
# 沙箱环境变量 API_KEY 设置为占位符值；对主机的出站请求将占位符替换为真实密钥。
sbx secret set-custom --host api.example.com --env API_KEY --value secret123

# 使用通配符主机覆盖共享一个密钥的多个子域。
sbx secret set-custom --host '*.coderabbit.ai' --env CODERABBIT_API_KEY --value secret123

# 使用多个 --host 标志用同一个密钥覆盖不相关的域。
sbx secret set-custom --host api.example.com --host api.other.io --env API_KEY --value secret123

# 限定于特定沙箱而非全局。
sbx secret set-custom --sandbox my-sandbox --host api.example.com --env API_KEY --value secret123

# 当服务从非常用头读取密钥时命名该头。
sbx secret set-custom --host api.example.com --env API_KEY --header X-Custom-Key --value secret123

# 仅更改存储密钥的头；其他所有内容保持不变。
sbx secret set-custom --placeholder sk-abc123 --header X-Custom-Key

# 带 {rand} 后缀的自定义占位符；CLI 打印生成的值。
sbx secret set-custom --host api.example.com --placeholder sk-{rand} --value secret123

# 从标准输入读取值以避免出现在 shell 历史和进程列表中。
printf '%s' "$API_KEY" | sbx secret set-custom --host api.example.com --env API_KEY --value-stdin

# 使用相同主机和环境变量轮换本地密钥。
printf '%s' "$API_KEY" | sbx --cloud=false secret set-custom --host api.example.com --env API_KEY --value-stdin

# 为一个主机存储云密钥。
printf '%s' "$API_KEY" | sbx --cloud secret set-custom --host api.example.com --env API_KEY --value-stdin
```
