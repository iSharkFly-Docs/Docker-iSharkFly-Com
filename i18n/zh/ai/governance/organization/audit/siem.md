---
title: 将审计事件转发到 SIEM
description: 将 Docker AI 治理审计事件转发到 Splunk、Dynatrace、Datadog、Sumo Logic 或 CrowdStrike Falcon Next-Gen SIEM。
---

# 将审计事件转发到 SIEM

> **订阅：** AI 治理  
> **适用于：** 管理员

将您的 Docker AI 治理审计事件发送到您的安全信息和事件管理 (SIEM) 系统，以便将 Docker 治理数据与其他安全信号集中在一起。如何做取决于您的审计记录交付到哪里：

- 使用云交付时，Docker 直接将事件转发到支持的 SIEM 目标。
- 使用本地交付时，您自己的日志发送器从每台机器收集审计文件。

## 从 Docker Cloud 转发事件

Docker 将审计事件从 Docker Cloud 转发到您在 Docker Home 中添加的 SIEM 目标。

### 支持的目标

| 目标                                                                                          | 连接方式           | 您需要什么                                                                            |
| ---------------------------------------------------------------------------------------------------- | -------------------------- | ---------------------------------------------------------------------------------------- |
| [Splunk Cloud](https://docs.splunk.com/)                                                             | HTTP Event Collector (HEC) | HEC 摄取 URL 和 HEC 令牌。可选地，Splunk 索引名称。                        |
| [Dynatrace](https://docs.dynatrace.com/)                                                             | Log Ingest API             | Log Ingest API URL 和具有 `logs.ingest` 范围的 API 令牌。                        |
| [Datadog](https://docs.datadoghq.com/)                                                               | HTTP 日志摄取 API        | Datadog 站点的日志摄取 URL 和 API 密钥。                                    |
| [Sumo Logic](https://www.sumologic.com/help/)                                                        | HTTP Source                | HTTP Source URL 和来自 HTTP Logs & Metrics 源的身份验证令牌。                    |
| [CrowdStrike Falcon Next-Gen SIEM](https://library.humio.com/logscale-api/log-shippers-hec-raw.html) | HEC / HTTP Event Connector | 来自连接器的 API URL 和 API 密钥。添加时在 API URL 后附加 `/raw`。 |

### 开始之前

您需要组织所有者访问权限，或具有 AI 治理审计权限的[自定义角色](/security/roles-and-permissions/custom-roles/)。

SIEM 转发需要为您的组织启用云交付。如果尚未启用，请在配置 SIEM 目标之前在 **AI Platform** > **Audit logs** > **Audit delivery** 下启用它。有关更多详细信息，请参阅[配置审计交付](/ai/governance/organization/audit/configure)。

收集您的目标需要的端点 URL 和凭据，在支持的目标中列出。某些目标需要您先创建连接器或源。

### 添加 SIEM 目标

1. 登录 [Docker Home](https://app.docker.com) 并选择您的组织。
1. 转到 **AI Platform** > **Audit logs**。
1. 打开 **Export & Connectors**。
1. 选择 **Add destination**。
1. 选择您的目标并完成表单。
1. 选择 **Save**。

Docker 在保存之前验证端点是否可以使用提供的凭据访问。如果验证失败，请检查 URL 和凭据是否正确，以及端点是否可从互联网访问。

### 编辑或删除目标

从 **SIEM forwarding** 列表中，选择目标旁边的菜单以编辑或删除它。编辑表单允许您更新凭据并为该目标打开或关闭转发。删除目标会永久删除端点及其存储的凭据，无法撤消。

## 使用日志发送器收集本地审计文件

使用本地交付时，每台机器将其审计记录写入其自己审计目录中的 `.jsonl` 文件。有关每个操作系统上的目录以及文件的命名方式，请参阅[记录存储位置](/ai/governance/organization/audit/#where-records-are-stored)。

将您的日志发送器指向审计目录，并配置它仅收集 `.jsonl` 文件。Splunk Universal Forwarder、Filebeat 和 CrowdStrike Falcon LogScale 等工具读取目录并将每行作为事件转发。由于进行中的记录保存在 `.tmp` 文件中直到最终确定，收集器永远不会看到部分记录。
