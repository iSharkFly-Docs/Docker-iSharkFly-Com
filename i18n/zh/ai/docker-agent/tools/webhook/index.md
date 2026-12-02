---
title: Webhook 工具
description: 可靠的出站通知到 Slack、Discord、Telegram、IFTTT 等。
---

# Webhook 工具

_可靠的出站通知到 Slack、Discord、Telegram、IFTTT 等。_

## 概述

webhook 工具集将通知传递到**您配置的**目标。
智能体仅提供消息文本：它永远不会看到或选择 URL，因为
webhook URL 本身就是凭据（Slack 和 Mattermost 嵌入一个秘密路径，
Discord 一个令牌，IFTTT 一个密钥，Telegram 一个机器人令牌）。

这不是通用 HTTP 客户端——那是 [`api`](/ai/docker-agent/tools/api/) 工具集。
webhook 工具集拥有*传递*：

- **至少一次传递。**瞬时失败（`429`、`5xx`、网络错误）
  以指数退避重试，遵守服务器的 `Retry-After`。`4xx`
  是永久的，立即失败而不浪费重试。
- **非阻塞。**调用在通知排队后立即返回，因此
  慢速或重试的端点永远不会阻塞智能体的回合。智能体被消息
  回来**仅当传递最终失败时**。
- **风暴保护。**在短窗口内发送到同一目标的相同消息
  被抑制，通知受速率限制，因此循环的智能体
  无法淹没频道。
- **提供商形状的负载。**每个服务的线格式为您应用。

## 配置

目标位于 `webhook_config` 中。对任何秘密使用 `${env.VAR}`——
值在调用时展开，永远不会存储在配置文件中。

```yaml
toolsets:
  - type: webhook
    webhook_config:
      provider: slack
      url: ${env.SLACK_WEBHOOK_URL}
```

| 字段 | 必需 | 描述 |
| --- | --- | --- |
| `url` | 是 | Webhook 端点。通常嵌入秘密——优先使用 `${env.VAR}`。 |
| `provider` | 否 | 负载形状（默认 `generic`）。 |
| `headers` | 否 | 额外头，用于使用令牌认证的端点。 |
| `chat_id` | 否 | 目标聊天——`provider: telegram` 必需。 |

工具集上的 `timeout`（秒）覆盖每请求 HTTP 超时。

## 提供商

| 提供商 | 发送的负载 | 秘密所在位置 |
| --- | --- | --- |
| `slack`, `mattermost`, `rocketchat`, `googlechat`, `teams`, `generic` | `{"text": message}` | 秘密 webhook URL |
| `discord` | `{"content": message}` | webhook URL 中的令牌 |
| `ifttt` | `{"value1": message, "value2": …, "value3": …}` | webhook URL 中的密钥 |
| `telegram` | `{"chat_id": …, "text": message}` | URL 中的机器人令牌，加上 `chat_id` |

接受别名：`msteams`/`microsoft_teams` → `teams`，`google_chat`/`gchat`
→ `googlechat`，`rocket.chat` → `rocketchat`。

### 每服务示例

```yaml
# Slack / Mattermost / Rocket.Chat — URL 是凭据
toolsets:
  - type: webhook
    webhook_config:
      provider: slack
      url: ${env.SLACK_WEBHOOK_URL}
```

```yaml
# Discord — 令牌是 webhook URL 的一部分
toolsets:
  - type: webhook
    webhook_config:
      provider: discord
      url: ${env.DISCORD_WEBHOOK_URL}
```

```yaml
# Telegram — URL 中的机器人令牌，chat_id 选择目标聊天
toolsets:
  - type: webhook
    webhook_config:
      provider: telegram
      url: https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/sendMessage
      chat_id: "123456789"
```

```yaml
# IFTTT — 密钥是触发器 URL 的一部分
toolsets:
  - type: webhook
    webhook_config:
      provider: ifttt
      url: https://maker.ifttt.com/trigger/build_failed/with/key/${env.IFTTT_KEY}
```

```yaml
# 使用 bearer 令牌认证的通用端点
toolsets:
  - type: webhook
    webhook_config:
      provider: generic
      url: https://alerts.example.com/notify
      headers:
        Authorization: Bearer ${env.ALERTS_TOKEN}
```

## `send_webhook`

| 参数 | 必需 | 描述 |
| --- | --- | --- |
| `message` | 是 | 要传递的消息文本。 |
| `value2`, `value3` | 否 | 额外 IFTTT 数据字段（`provider: ifttt`）。 |

排队后立即返回。成功时不会发生任何其他事情；如果传递
最终失败，智能体收到说明此情况的消息。

## 示例

```yaml
agents:
  root:
    model: openai/gpt-5-mini
    instruction: 如果检查失败，使用 send_webhook 通知团队。
    toolsets:
      - type: webhook
        webhook_config:
          provider: slack
          url: ${env.SLACK_WEBHOOK_URL}
```

> [!NOTE]
> 对非公共地址的请求被拒绝（SSRF 安全 HTTP 客户端），
> 配置的 URL 永远不会回显给模型或错误消息中。
