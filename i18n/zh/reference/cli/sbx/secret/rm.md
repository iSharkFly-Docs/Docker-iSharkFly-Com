---
title: sbx secret rm
description: 移除密钥
---

# sbx secret rm

**描述：** 移除密钥

**用法：** `sbx secret rm [SERVICE] [flags]`

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--all` |  | 移除所有范围内的每个存储密钥 |
| `--all-sandboxes` |  | 移除注入每个沙箱的注册表凭据（需要 --registry） |
| `-f`, `--force` |  | 删除而不确认提示 |
| `--placeholder` |  | 自定义模式：占位符值 |
| `--registry` |  | 要移除拉取凭据的注册表主机名 |
| `--sandbox` |  | 将移除限定于一个沙箱（默认：交互选择时为所有范围，有 SERVICE 时为全局） |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 按编号选择要移除的现有密钥
sbx secret rm

# 移除全局密钥
sbx secret rm github

# 移除沙箱范围的密钥
sbx secret rm openai --sandbox my-sandbox

# 不确认直接移除
sbx secret rm github -f

# 从全局范围移除 OpenAI 或 Anthropic 凭据（OAuth 和/或 API 密钥）
sbx secret rm openai
sbx secret rm anthropic

# 通过指定占位符值移除自定义密钥
sbx secret rm --placeholder docker-placeholder-value

# 移除注册表拉取凭据（移除仅主机和全局条目）
sbx secret rm --registry ghcr.io -f

# 仅移除全局（所有沙箱）注册表凭据
sbx secret rm --all-sandboxes --registry ghcr.io -f

# 移除每个范围内的每个存储密钥（服务密钥、自定义密钥、OAuth 令牌和注册表凭据）
sbx secret rm --all

# 通过名称或其路由的主机移除云自定义密钥
sbx --cloud secret rm api-example-com
sbx --cloud secret rm --host api.example.com
```
