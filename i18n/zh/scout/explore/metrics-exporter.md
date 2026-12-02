---
title: Docker Scout 指标导出器
description: |-
  了解如何使用 Prometheus 从 Docker Scout 抓取数据，以使用 Grafana 创建您自己的
  漏洞和策略仪表板
---

# Docker Scout 指标导出器

Docker Scout 公开了一个指标 HTTP 端点，让您可以使用 Prometheus 或 Datadog 从 Docker Scout 抓取漏洞和策略数据。有了这个，您可以创建自己的自托管 Docker Scout 仪表板来可视化供应链指标。

## 指标

指标端点公开以下指标：

| 指标                          | 描述                                         | 标签                            | 类型  |
| ------------------------------- | --------------------------------------------------- | --------------------------------- | ----- |
| `scout_stream_vulnerabilities`  | 流中的漏洞                         | `streamName`、`severity`          | Gauge |
| `scout_policy_compliant_images` | 流中符合策略的镜像数量           | `id`、`displayName`、`streamName` | Gauge |
| `scout_policy_evaluated_images` | 针对流中策略评估的镜像总数 | `id`、`displayName`、`streamName` | Gauge |

> **流（Streams）**
>
> 在 Docker Scout 中，流概念是[环境](/scout/integrations/environment/)的超集。流包括您定义的所有运行时环境，以及特殊的 `latest-indexed` 流。`latest-indexed` 流包含每个仓库最近推送（和分析）的标签。
>
> 流主要是 Docker Scout 中的内部概念，除了通过此指标端点公开的数据之外。
{ #stream }

## 创建访问令牌

要从您的组织导出指标，首先确保您的组织已注册 Docker Scout。然后，创建一个个人访问令牌（PAT）- 一个允许导出器对 Docker Scout API 进行身份验证的密钥令牌。

PAT 不需要任何特定权限，但必须由 Docker 组织的所有者创建。要创建 PAT，请按照[创建访问令牌](/security/access-tokens/personal-access-tokens)中的步骤操作。

创建 PAT 后，将其存储在安全的位置。在抓取指标时，您需要向导出器提供此令牌。

## Prometheus

本节介绍如何使用 Prometheus 抓取指标端点。

### 为您的组织添加作业

在 Prometheus 配置文件中，为您的组织添加一个新作业。该作业应包含以下配置；将 `ORG` 替换为您的组织名称：

```yaml
scrape_configs:
  - job_name: <ORG>
    metrics_path: /v1/exporter/org/<ORG>/metrics
    scheme: https
    static_configs:
      - targets:
          - api.scout.docker.com
```

`targets` 字段中的地址设置为 Docker Scout API 的域名 `api.scout.docker.com`。确保没有防火墙规则阻止服务器与此端点通信。

### 添加持有者令牌身份验证

要使用 Prometheus 从 Docker Scout 导出器端点抓取指标，您需要配置 Prometheus 使用 PAT 作为持有者令牌。导出器要求在请求的 `Authorization` 标头中传递 PAT。

更新 Prometheus 配置文件以包含 `authorization` 配置块。此块将 PAT 定义为存储在文件中的持有者令牌：

```yaml
scrape_configs:
  - job_name: $ORG
    authorization:
      type: Bearer
      credentials_file: /etc/prometheus/token
```

文件的内容应该是纯文本的 PAT：

```console
dckr_pat_...
```

如果您在 Docker 容器或 Kubernetes pod 中运行 Prometheus，请使用卷或密钥将文件挂载到容器中。

最后，重新启动 Prometheus 以应用更改。

### Prometheus 示例项目

如果您没有设置 Prometheus 服务器，可以使用 Docker Compose 运行一个[示例项目](https://github.com/dockersamples/scout-metrics-exporter)。该示例包括一个 Prometheus 服务器，用于抓取注册了 Docker Scout 的 Docker 组织的指标，以及一个带有预配置仪表板的 Grafana 来可视化漏洞和策略指标。

1. 克隆启动模板以引导一组 Compose 服务来抓取和可视化 Docker Scout 指标端点：

   ```console
   $ git clone git@github.com:dockersamples/scout-metrics-exporter.git
   $ cd scout-metrics-exporter/prometheus
   ```

2. [创建 Docker 访问令牌](/security/access-tokens/personal-access-tokens)并将其存储在模板目录下 `/prometheus/prometheus/token` 的纯文本文件中。

   ```plaintext [token]
   $ echo $DOCKER_PAT > ./prometheus/token
   ```

3. 在 `/prometheus/prometheus/prometheus.yml` 的 Prometheus 配置文件中，将第 6 行的 `metrics_path` 属性中的 `ORG` 替换为您的 Docker 组织的命名空间。

   ```yaml{6} [prometheus/prometheus.yml]
   global:
     scrape_interval: 60s
     scrape_timeout: 40s
   scrape_configs:
     - job_name: Docker Scout policy
       metrics_path: /v1/exporter/org/<ORG>/metrics
       scheme: https
       static_configs:
         - targets:
             - api.scout.docker.com
       authorization:
         type: Bearer
         credentials_file: /etc/prometheus/token
   ```

4. 启动 Compose 服务。

   ```console
   docker compose up -d
   ```

   此命令启动两个服务：Prometheus 服务器和 Grafana。Prometheus 从 Docker Scout 端点抓取指标，Grafana 使用预配置的仪表板可视化指标。

要停止演示并清理创建的所有资源，请运行：

```console
docker compose down -v
```

### 访问 Prometheus

启动服务后，您可以通过访问 <http://localhost:9090> 访问 Prometheus 表达式浏览器。Prometheus 服务器在 Docker 容器中运行，可在端口 9090 上访问。

几秒钟后，您应该在 <http://localhost:9090/targets> 的 Prometheus UI 中看到指标端点作为目标。

### 在 Grafana 中查看指标

要查看 Grafana 仪表板，请转到 <http://localhost:3000/dashboards>，并使用 Docker Compose 文件中定义的凭据登录（用户名：`admin`，密码：`grafana`）。

仪表板已预配置为可视化 Prometheus 抓取的漏洞和策略指标。

## Datadog

本节介绍如何使用 Datadog 抓取指标端点。Datadog 通过运行可自定义的[代理](https://docs.datadoghq.com/agent/?tab=Linux)来拉取监控数据，该代理抓取可用端点以获取任何公开的指标。OpenMetrics 和 Prometheus 检查包含在代理中，因此您无需在容器或主机上安装其他任何内容。

本指南假设您拥有 Datadog 帐户和 Datadog API 密钥。请参阅 [Datadog 文档](https://docs.datadoghq.com/agent)开始使用。

### 配置 Datadog 代理

要开始收集指标，您需要编辑代理的 OpenMetrics 检查配置文件。如果您将代理作为容器运行，则必须将此类文件挂载在 `/etc/datadog-agent/conf.d/openmetrics.d/conf.yaml`。

以下示例显示了一个 Datadog 配置：

- 指定针对 `dockerscoutpolicy` Docker 组织的 OpenMetrics 端点
- 一个 `namespace`，所有收集的指标都将以此为前缀
- 您希望代理抓取的[`metrics`](#metrics)（`scout_*`）
- 一个 `auth_token` 部分，供 Datadog 代理对指标端点进行身份验证，使用 Docker PAT 作为持有者令牌。

```yaml
instances:
  - openmetrics_endpoint: "https://api.scout.docker.com/v1/exporter/org/dockerscoutpolicy/metrics"
    namespace: "scout-metrics-exporter"
    metrics:
      - scout_*
    auth_token:
      reader:
        type: file
        path: /var/run/secrets/scout-metrics-exporter/token
      writer:
        type: header
        name: Authorization
        value: Bearer <TOKEN>
```

> [!IMPORTANT]
>
> 不要替换前面配置示例中的 `<TOKEN>` 占位符。它必须保持原样。只需确保 Docker PAT 正确挂载到指定文件系统路径中的 Datadog 代理中。将文件另存为 `conf.yaml` 并重新启动代理。

创建您自己的 Datadog 代理配置时，请确保编辑 `openmetrics_endpoint` 属性以定位您的组织，方法是将 `dockerscoutpolicy` 替换为您的 Docker 组织的命名空间。

### Datadog 示例项目

如果您没有设置 Datadog 服务器，可以使用 Docker Compose 运行一个[示例项目](https://github.com/dockersamples/scout-metrics-exporter)。该示例包括一个以容器形式运行的 Datadog 代理，用于抓取注册了 Docker Scout 的 Docker 组织的指标。此示例项目假设您拥有 Datadog 帐户、API 密钥和 Datadog 站点。

1. 克隆启动模板以引导 Datadog Compose 服务来抓取 Docker Scout 指标端点：

   ```console
   $ git clone git@github.com:dockersamples/scout-metrics-exporter.git
   $ cd scout-metrics-exporter/datadog
   ```

2. [创建 Docker 访问令牌](/security/access-tokens/personal-access-tokens)并将其存储在模板目录下 `/datadog/token` 的纯文本文件中。

   ```plaintext [token]
   $ echo $DOCKER_PAT > ./token
   ```

3. 在 `/datadog/compose.yaml` 文件中，使用您的 Datadog 部署的值更新 `DD_API_KEY` 和 `DD_SITE` 环境变量。

   ```yaml{5-6}
     datadog-agent:
       container_name: datadog-agent
       image: gcr.io/datadoghq/agent:7
       environment:
         - DD_API_KEY=${DD_API_KEY} # e.g. 1b6b3a42...
         - DD_SITE=${DD_SITE} # e.g. datadoghq.com
         - DD_DOGSTATSD_NON_LOCAL_TRAFFIC=true
       volumes:
         - /var/run/docker.sock:/var/run/docker.sock:ro
         - ./conf.yaml:/etc/datadog-agent/conf.d/openmetrics.d/conf.yaml:ro
         - ./token:/var/run/secrets/scout-metrics-exporter/token:ro
   ```

   `volumes` 部分将 Docker 套接字从主机挂载到容器。这是在作为容器运行时获取准确主机名所必需的（[更多详细信息在此处](https://docs.datadoghq.com/agent/troubleshooting/hostname_containers/)）。

   它还挂载代理的配置文件和 Docker 访问令牌。

4. 编辑 `/datadog/config.yaml` 文件，将 `openmetrics_endpoint` 属性中的占位符 `<ORG>` 替换为您要收集指标的 Docker 组织的命名空间。

   ```yaml{2}
   instances:
     - openmetrics_endpoint: "https://api.scout.docker.com/v1/exporter/org/<<ORG>>/metrics"
       namespace: "scout-metrics-exporter"
   # ...
   ```

5. 启动 Compose 服务。

   ```console
   docker compose up -d
   ```

如果配置正确，当您运行代理的状态命令时，您应该会在运行检查下看到 OpenMetrics 检查，其输出应类似于：

```text
openmetrics (4.2.0)
-------------------
  Instance ID: openmetrics:scout-prometheus-exporter:6393910f4d92f7c2 [OK]
  Configuration Source: file:/etc/datadog-agent/conf.d/openmetrics.d/conf.yaml
  Total Runs: 1
  Metric Samples: Last Run: 236, Total: 236
  Events: Last Run: 0, Total: 0
  Service Checks: Last Run: 1, Total: 1
  Average Execution Time : 2.537s
  Last Execution Date : 2024-05-08 10:41:07 UTC (1715164867000)
  Last Successful Execution Date : 2024-05-08 10:41:07 UTC (1715164867000)
```

有关选项的完整列表，请查看通用 OpenMetrics 检查的此[示例配置文件](https://github.com/DataDog/integrations-core/blob/master/openmetrics/datadog_checks/openmetrics/data/conf.yaml.example)。

### 可视化您的数据

配置代理抓取 Prometheus 指标后，您可以使用它们来构建全面的 Datadog 图表、仪表板和警报。

转到您的[指标摘要页面](https://app.datadoghq.com/metric/summary?filter=scout_prometheus_exporter)以查看从此示例收集的指标。此配置将在命名空间 `scout_metrics_exporter` 下收集所有以 `scout_` 开头的公开指标。

![datadog_metrics_summary](/assets/scout/images/datadog_metrics_summary.png)

以下屏幕截图显示了包含特定[流](#stream)的漏洞和策略合规性图表的 Datadog 仪表板示例。

![datadog_dashboard_1](/assets/scout/images/datadog_dashboard_1.png)
![datadog_dashboard_2](/assets/scout/images/datadog_dashboard_2.png)

> 图表中的线条看起来很平的原因是由于漏洞本身的性质（它们不经常变化）以及日期选择器中选择的短时间间隔。

## 抓取间隔

默认情况下，Prometheus 和 Datadog 以 15 秒的间隔抓取指标。由于漏洞数据本身的性质，通过此 API 公开的指标不太可能以高频率变化。因此，默认情况下，指标端点具有 60 分钟的缓存，这意味着建议 60 分钟或更长的抓取间隔。如果您将抓取间隔设置为少于 60 分钟，您将在该时间窗口内的多次抓取中看到相同的数据。

要更改抓取间隔：

- Prometheus：在全局或作业级别的 Prometheus 配置文件中设置 `scrape_interval` 字段。
- Datadog：在 Datadog 代理配置文件中设置 `min_collection_interval` 属性，请参阅 [Datadog 文档](https://docs.datadoghq.com/developers/custom_checks/write_agent_check/#updating-the-collection-interval)。

## 撤销访问令牌

如果您怀疑您的 PAT 已被泄露或不再需要，您可以随时撤销它。要撤销 PAT，请按照[创建和管理访问令牌](/security/access-tokens/personal-access-tokens)中的步骤操作。

撤销 PAT 会立即使令牌无效，并阻止 Prometheus 使用该令牌抓取指标。您需要创建一个新的 PAT 并更新 Prometheus 配置以使用新令牌。
