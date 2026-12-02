---
title: 构建垃圾回收
description: 了解 BuildKit 守护进程中的垃圾回收
---

# 构建垃圾回收

虽然 [`docker builder prune`](/reference/cli/docker/builder/prune) 或 [`docker buildx prune`](/reference/cli/docker/buildx/prune) 命令会立即运行,但垃圾回收(GC)会定期运行并遵循有序的清理策略列表。当缓存大小过大或缓存过期时,BuildKit 守护进程会清理构建缓存。

对于大多数用户来说,默认的 GC 行为已经足够,不需要任何干预。高级用户,特别是那些处理大规模构建、自管理构建器或存储环境受限的用户,可能会从自定义这些设置中受益,以更好地适应他们的工作流程需求。以下部分解释了 GC 的工作原理,并提供了通过自定义配置来调整其行为的指导。

## 垃圾回收策略

GC 策略定义了一组规则,用于确定如何管理和清理构建缓存。这些策略包括何时删除缓存条目的标准,例如缓存的年龄、使用的空间量以及要清理的缓存记录类型。

每个 GC 策略按顺序评估,从最具体的标准开始,如果之前的策略没有释放足够的缓存,则继续执行更广泛的规则。这使 BuildKit 能够优先处理缓存条目,在确保系统保持性能和可用性的同时保留最有价值的缓存。

例如,假设您有以下 GC 策略:

1. 查找在过去 48 小时内未使用的"陈旧"缓存记录,并删除记录直到最多剩余 5GB 的"陈旧"缓存。
2. 如果构建缓存大小超过 10GB,则删除记录直到总缓存大小不超过 10GB。

第一条规则更具体,优先处理陈旧的缓存记录,并为价值较低的缓存类型设置较低的限制。第二条规则施加了更高的硬性限制,适用于任何类型的缓存记录。使用这些策略,如果您有 11GB 的构建缓存,其中:

- 7GB 是"陈旧"缓存
- 4GB 是其他更有价值的缓存

GC 清理将在第一条策略下删除 2GB 的陈旧缓存,总共留下 9GB 的缓存,这意味着第二条策略不需要清理任何更多的缓存。

默认的 GC 策略(大约)是:

1. 删除可以重新生成的缓存,例如来自本地目录或远程 Git 仓库的构建上下文以及缓存挂载,如果超过 48 小时未使用。
2. 删除在构建中超过 60 天未使用的缓存。
3. 删除超过构建缓存大小限制的非共享缓存。非共享缓存记录指的是未被其他资源使用的层 blob(通常是镜像层)。
4. 删除超过构建缓存大小限制的任何构建缓存。

精确的算法和配置策略的方式略有不同,具体取决于您使用的构建器类型。有关更多详细信息,请参阅[配置](#configuration)。

## 配置

> [!NOTE]
> 如果您对默认的垃圾回收行为感到满意,并且不需要微调其设置,则可以跳过本节。默认配置适用于大多数用例,不需要额外设置。

根据您使用的[构建驱动](/build/builders/drivers/)类型,您将使用不同的配置文件来更改构建器的 GC 设置:

- 如果您使用 Docker Engine 的默认构建器(`docker` 驱动),请使用 [Docker 守护进程配置文件](#docker-daemon-configuration-file)。
- 如果您使用自定义构建器,请使用 [BuildKit 配置文件](#buildkit-configuration-file)。

### Docker 守护进程配置文件

如果您使用默认的 [`docker` 驱动](/build/builders/drivers/docker),GC 在 [`daemon.json` 配置文件](/reference/cli/dockerd#daemon-configuration-file)中配置,或者如果您使用 Docker Desktop,在 [**设置 > Docker 引擎**](/desktop/settings-and-maintenance/settings)中配置。

以下片段显示了 Docker Desktop 用户的 `docker` 驱动的默认构建器配置:

```json
{
  "builder": {
    "gc": {
      "defaultKeepStorage": "20GB",
      "enabled": true
    }
  }
}
```

`defaultKeepStorage` 选项配置构建缓存的大小限制,这会影响 GC 策略。`docker` 驱动的默认策略工作如下:

1. 如果超过 48 小时未使用的临时构建缓存超过 `defaultKeepStorage` 的 13.8%,或至少 512MB,则删除它。
2. 删除超过 60 天未使用的构建缓存。
3. 删除超过 `defaultKeepStorage` 限制的非共享构建缓存。
4. 删除超过 `defaultKeepStorage` 限制的任何构建缓存。

鉴于 Docker Desktop 的 `defaultKeepStorage` 默认值为 20GB,默认 GC 策略解析为:

```json
{
  "builder": {
    "gc": {
      "enabled": true,
      "policy": [
        {
          "reservedSpace": "2.764GB",
          "keepDuration": "48h",
          "filter": [
            "type=source.local,type=exec.cachemount,type=source.git.checkout"
          ]
        },
        { "reservedSpace": "20GB", "keepDuration": ["1440h"] },
        { "reservedSpace": "20GB" },
        { "reservedSpace": "20GB", "all": true }
      ]
    }
  }
}
```

调整 `docker` 驱动的构建缓存配置的最简单方法是调整 `defaultKeepStorage` 选项:

- 如果您认为 GC 过于激进,请增加限制。
- 如果您需要节省空间,请减少限制。

#### Docker 守护进程配置文件中的自定义 GC 策略

如果您需要更多控制,可以直接定义自己的 GC 策略。以下示例定义了一个更保守的 GC 配置,其策略如下:

1. 如果构建缓存超过 50GB,则删除超过 1440 小时或 60 天未使用的缓存条目。
2. 如果构建缓存超过 50GB,则删除非共享缓存条目。
3. 如果构建缓存超过 100GB,则删除任何缓存条目。

```json
{
  "builder": {
    "gc": {
      "enabled": true,
      "policy": [
        { "reservedSpace": "50GB", "keepDuration": ["1440h"] },
        { "reservedSpace": "50GB" },
        { "reservedSpace": "100GB", "all": true }
      ]
    }
  }
}
```

> [!NOTE]
> 在 Docker 守护进程配置文件中,GC 过滤器中的"等于"运算符使用单个 `=` 表示,而 BuildKit 的配置文件使用 `==`:
>
> | `daemon.json`       | `buildkitd.toml`     |
> | ------------------- | -------------------- |
> | `type=source.local` | `type==source.local` |
> | `private=true`      | `private==true`      |
> | `shared=true`       | `shared==true`       |
>
> 有关可用 GC 过滤器的信息,请参阅 [prune 过滤器](/reference/cli/docker/buildx/prune#filter)。`daemon.json` 中的 GC 配置支持除 `mutable` 和 `immutable` 之外的所有过滤器。

### BuildKit 配置文件

对于除 `docker` 之外的构建驱动,GC 使用 [`buildkitd.toml`](/build/buildkit/toml-configuration) 配置文件进行配置。此文件使用以下高级配置选项,您可以使用这些选项来调整 BuildKit 应该为缓存使用多少磁盘空间的阈值:

| 选项            | 描述                                                                             | 默认值                                        |
| --------------- | -------------------------------------------------------------------------------- | --------------------------------------------- |
| `reservedSpace` | BuildKit 允许为缓存分配的最小磁盘空间量。低于此阈值的使用不会在垃圾回收期间回收。 | 总磁盘空间的 10% 或 10GB(以较低者为准)        |
| `maxUsedSpace`  | BuildKit 允许使用的最大磁盘空间量。超过此阈值的使用将在垃圾回收期间回收。         | 总磁盘空间的 60% 或 100GB(以较低者为准)       |
| `minFreeSpace`  | 必须保持空闲的磁盘空间量。                                                       | 20GB                                          |

您可以将这些选项设置为字节数、单位字符串(例如 `512MB`)或总磁盘大小的百分比。更改这些选项会影响 BuildKit worker 使用的默认 GC 策略。使用默认阈值,GC 策略解析如下:

```toml
# 全局默认值
[worker.oci]
  gc = true
  reservedSpace = "10GB"
  maxUsedSpace = "100GB"
  minFreeSpace = "20%"

# 策略 1
[[worker.oci.gcpolicy]]
  filters = [ "type==source.local", "type==exec.cachemount", "type==source.git.checkout" ]
  keepDuration = "48h"
  maxUsedSpace = "512MB"

# 策略 2
[[worker.oci.gcpolicy]]
  keepDuration = "1440h" # 60 天
  reservedSpace = "10GB"
  maxUsedSpace = "100GB"

# 策略 3
[[worker.oci.gcpolicy]]
  reservedSpace = "10GB"
  maxUsedSpace = "100GB"

# 策略 4
[[worker.oci.gcpolicy]]
  all = true
  reservedSpace = "10GB"
  maxUsedSpace = "100GB"
```

实际上,这意味着:

- 策略 1:如果构建缓存超过 512MB,BuildKit 会删除在过去 48 小时内未使用的本地构建上下文、远程 Git 上下文和缓存挂载的缓存记录。
- 策略 2:如果磁盘使用超过 100GB,则删除超过 60 天的非共享构建缓存,确保至少 10GB 的磁盘空间保留用于缓存。
- 策略 3:如果磁盘使用超过 100GB,则删除任何非共享缓存,确保至少 10GB 的磁盘空间保留用于缓存。
- 策略 4:如果磁盘使用超过 100GB,则删除所有缓存(包括共享和内部记录),确保至少 10GB 的磁盘空间保留用于缓存。

`reservedSpace` 在定义构建缓存大小的下限方面具有最高优先级。如果 `maxUsedSpace` 或 `minFreeSpace` 会定义更低的值,最小缓存大小将永远不会低于 `reservedSpace`。

如果同时设置了 `reservedSpace` 和 `maxUsedSpace`,GC 清理会导致缓存大小介于这些阈值之间。例如,如果 `reservedSpace` 设置为 10GB,`maxUsedSpace` 设置为 20GB,则 GC 运行后的缓存量少于 20GB,但至少 10GB。

您还可以定义完全自定义的 GC 策略。自定义策略还允许您定义过滤器,这使您可以精确定位给定策略允许清理的缓存条目类型。

#### BuildKit 中的自定义 GC 策略

自定义 GC 策略使您能够微调 BuildKit 如何管理其缓存,并让您根据缓存类型、持续时间或磁盘空间阈值等标准完全控制缓存保留。如果您需要完全控制缓存阈值以及应该如何优先处理缓存记录,定义自定义 GC 策略是正确的方法。

要定义自定义 GC 策略,请在 `buildkitd.toml` 中使用 `[[worker.oci.gcpolicy]]` 配置块。每个策略定义该策略将使用的阈值。如果您使用自定义策略,`reservedSpace`、`maxUsedSpace` 和 `minFreeSpace` 的全局值不适用。

以下是一个配置示例:

```toml
# 自定义 GC 策略 1:删除超过 24 小时未使用的本地上下文
[[worker.oci.gcpolicy]]
  filters = ["type==source.local"]
  keepDuration = "24h"
  reservedSpace = "5GB"
  maxUsedSpace = "50GB"

# 自定义 GC 策略 2:删除超过 30 天的远程 Git 上下文
[[worker.oci.gcpolicy]]
  filters = ["type==source.git.checkout"]
  keepDuration = "720h"
  reservedSpace = "5GB"
  maxUsedSpace = "30GB"

# 自定义 GC 策略 3:如果磁盘使用超过 90GB,则激进地清理所有缓存
[[worker.oci.gcpolicy]]
  all = true
  reservedSpace = "5GB"
  maxUsedSpace = "90GB"
```

除了 `reservedSpace`、`maxUsedSpace` 和 `minFreeSpace` 阈值之外,在定义 GC 策略时,您还有两个额外的配置选项:

- `all`:默认情况下,BuildKit 会在 GC 期间排除一些缓存记录被清理。将此选项设置为 `true` 将允许清理任何缓存记录。
- `filters`:过滤器允许您指定 GC 策略允许清理的特定类型的缓存记录。

有关可用 GC 过滤器的信息,请参阅 [buildx prune 过滤器](/reference/cli/docker/buildx/prune#filter)。
