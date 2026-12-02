---
title: buildkitd.toml
---

# buildkitd.toml

用于配置 buildkitd 守护进程设置的 TOML 文件包含一个简短的全局设置列表,后跟一系列针对守护进程配置特定区域的部分。

文件路径对于 rootful 模式是 `/etc/buildkit/buildkitd.toml`,对于 rootless 模式是 `~/.config/buildkit/buildkitd.toml`。可以使用 `--config` 标志或 `BUILDKITD_CONFIG` 环境变量设置不同的路径。

以下是完整的 `buildkitd.toml` 配置示例。
请注意,某些配置选项仅在边缘情况下有用。

```toml
# root 是存储所有 buildkit 状态的位置。
root = "/var/lib/buildkit"
# insecure-entitlements 允许不安全的权限,默认禁用。
insecure-entitlements = [ "network.host", "security.insecure", "device" ]
# proxyNetwork 为所有构建启用代理网络强制,默认禁用。
# 也可以使用 buildkitd --proxy-network 启用。
proxyNetwork = true
# provenanceEnvDir 是加载额外配置的目录,该配置会添加
# 到构建的来源证明中:
# slsa v0.2: invocation.environment.*
# slsa v1: buildDefinition.internalParameters.*
provenanceEnvDir = "/etc/buildkit/provenance.d"

[log]
  # log formatter: json 或 text
  format = "text"

  # log level (error/warn/info/debug/trace)
  level = "info"

[dns]
  nameservers=["1.1.1.1","8.8.8.8"]
  options=["edns0"]
  searchDomains=["example.com"]

[grpc]
  address = [ "tcp://0.0.0.0:1234" ]
  # debugAddress 是用于附加 go 分析和调试器的地址。
  debugAddress = "0.0.0.0:6060"
  uid = 0
  gid = 0
  [grpc.tls]
    cert = "/etc/buildkit/tls.crt"
    key = "/etc/buildkit/tls.key"
    ca = "/etc/buildkit/tlsca.crt"

[otel]
  # OTEL 收集器跟踪套接字路径
  socketPath = "/run/buildkit/otel-grpc.sock"

[cdi]
  # 禁用容器设备接口 (CDI) 的支持。
  disabled = true
  # 要扫描 CDI 规范文件的目录列表。有关 CDI
  # 规范的更多详细信息,请参阅 https://github.com/cncf-tags/container-device-interface/blob/main/SPEC.md#cdi-json-specification
  specDirs = ["/etc/cdi", "/var/run/cdi", "/etc/buildkit/cdi"]

# 存储有关已完成构建命令信息的构建历史 API 的配置
[history]
  # maxAge 是要保留的历史记录条目的最大年龄,以秒为单位。
  maxAge = 172800
  # maxEntries 是要保留的历史记录条目的最大数量。当省略
  # history 部分时,默认值为 50。如果仅设置 maxAge,
  # 则删除所有早于 maxAge 的条目。
  # 将此值设置为 0 可防止记录新的构建历史,包括
  # active-build 事件。现有记录在正常 GC 之前保持可用。
  maxEntries = 50

[compaction]
  # 选择加入元数据数据库维护,独立于缓存 GC。
  enabled = false
  # 自动资格检查之间提交的写入事务。
  writesPerCheck = 10000
  # 在提交写入后,最多每五分钟对数据库大小进行一次采样。
  # 增长触发的资格检查的初始最小数据库大小。
  sizeWatermark = 134217728
  # 压缩后,从压缩大小按此百分比增长下一个大小水位线。
  sizeGrowthPercent = 100
  # 任一阈值都可以触发压缩,受百分比下限的限制。
  minReclaimBytes = 268435456
  # 估计可回收的数据库文件百分比。
  minReclaimPercent = 30
  # 最小可回收百分比,即使达到 minReclaimBytes。
  minReclaimPercentFloor = 10
  # 等待没有活动事务和此间隔而没有数据库活动。
  idleTimeout = "1m"
  # 为到达的写入者取消这么多次尝试,然后让下一次复制完成。
  # 写入者可能会等待完整的复制持续时间。零强制第一次尝试。
  maxRetry = 3

[worker.oci]
  enabled = true
  # platforms 是手动配置的平台,如果未设置则自动检测。
  platforms = [ "linux/amd64", "linux/arm64" ]
  snapshotter = "auto" # overlayfs 或 native,默认值为 "auto"。
  rootless = false # 有关 rootless 模式的详细信息,请参阅 docs/rootless.md。
  # 是否在主 pid 命名空间中运行子进程,这对于
  # 在容器内运行 rootless buildkit 很有用。
  noProcessSandbox = false
  # gc 启用/禁用垃圾回收
  gc = true
  # reservedSpace 是保证此 buildkit 工作器保留的最小磁盘空间量 - 低于此阈值的任何使用量都不会
  # 在垃圾回收期间回收。
  # 所有磁盘空间参数可以是整数字节数(例如
  # 512000000)、带单位的字符串(例如 "512MB")或总磁盘空间的字符串百分比
  # (例如 "10%")
  reservedSpace = "30%"
  # maxUsedSpace 是此 buildkit 工作器可以使用的最大磁盘空间量 - 高于此阈值的任何使用量都会在垃圾回收期间回收
  # 。
  maxUsedSpace = "60%"
  # minFreeSpace 是垃圾回收器将尝试留下的目标可用磁盘空间量 - 但是,它永远不会低于
  # reservedSpace。
  minFreeSpace = "20GB"
  # 替代 OCI 工作器二进制名称(例如 'crun'),默认情况下使用
  # buildkit-runc 或 runc 二进制文件
  binary = ""
  # 应该用于约束构建容器的 apparmor 配置文件的名称。
  # 在创建工作器之前,配置文件应该已经加载(由更高级别的系统)。
  apparmor-profile = ""
  # 限制可以同时运行的并行构建步骤数
  max-parallelism = 4
  # 维护可重用 CNI 网络命名空间池以分摊
  # 分配和释放命名空间的开销
  cniPoolSize = 16

  [worker.oci.labels]
    "foo" = "bar"

  [[worker.oci.gcpolicy]]
    # reservedSpace 是保证此策略保留的最小磁盘空间量 - 低于此阈值的任何使用量都不会在垃圾回收期间
    # 回收。
    reservedSpace = "512MB"
    # maxUsedSpace 是此策略可以使用的最大磁盘空间量 - 高于此阈值的任何使用量都会在垃圾回收期间回收
    # 。
    maxUsedSpace = "1GB"
    # minFreeSpace 是垃圾回收器将尝试留下的目标可用磁盘空间量 - 但是,它永远不会低于
    # reservedSpace。
    minFreeSpace = "10GB"
    # keepDuration 可以是整数秒数(例如 172800)或
    # 字符串持续时间(例如 "48h")
    keepDuration = "48h"
    filters = [ "type==source.local", "type==exec.cachemount", "type==source.git.checkout"]
  [[worker.oci.gcpolicy]]
    all = true
    reservedSpace = 1024000000

[worker.containerd]
  address = "/run/containerd/containerd.sock"
  enabled = true
  platforms = [ "linux/amd64", "linux/arm64" ]
  namespace = "buildkit"

  # gc 启用/禁用垃圾回收
  gc = true
  # reservedSpace 是保证此 buildkit 工作器保留的最小磁盘空间量 - 低于此阈值的任何使用量都不会
  # 在垃圾回收期间回收。
  # 所有磁盘空间参数可以是整数字节数(例如
  # 512000000)、带单位的字符串(例如 "512MB")或总磁盘空间的字符串百分比
  # (例如 "10%")
  reservedSpace = "30%"
  # maxUsedSpace 是此 buildkit 工作器可以使用的最大磁盘空间量 - 高于此阈值的任何使用量都会在垃圾回收期间回收
  # 。
  maxUsedSpace = "60%"
  # minFreeSpace 是垃圾回收器将尝试留下的目标可用磁盘空间量 - 但是,它永远不会低于
  # reservedSpace。
  minFreeSpace = "20GB"
  # 限制可以同时运行的并行构建步骤数
  max-parallelism = 4
  # 维护可重用 CNI 网络命名空间池以分摊
  # 分配和释放命名空间的开销
  cniPoolSize = 16
  # defaultCgroupParent 设置所有容器的父 cgroup。
  defaultCgroupParent = "buildkit"
  # hypervIsolation 为 Windows 容器启用 Hyper-V 隔离。
  hypervIsolation = false

  [worker.containerd.labels]
    "foo" = "bar"

  # 配置 containerd 运行时
  [worker.containerd.runtime]
    name = "io.containerd.runc.v2"
    path = "/path/to/containerd/runc/shim"
    options = { BinaryName = "runc" }

  [[worker.containerd.gcpolicy]]
    reservedSpace = 512000000
    keepDuration = 172800
    filters = [ "type==source.local", "type==exec.cachemount", "type==source.git.checkout"]
  [[worker.containerd.gcpolicy]]
    all = true
    reservedSpace = 1024000000

# registry 配置用于缓存导入或输出的新 Docker 注册表。
[registry."docker.io"]
  # 镜像配置用于处理路径,以防镜像注册表需要 /project 路径而不仅仅是 host:port
  mirrors = ["yourmirror.local:5000", "core.harbor.domain/proxy.docker.io"]
  # 使用纯 HTTP 连接到镜像。
  http = true
  # 使用带有自签名证书的 HTTPS。不要与 `http` 一起启用此选项。
  insecure = true
  # 如果您使用带有自签名证书的令牌身份验证,
  # 那么 buildctl 也需要信任令牌提供者 CA(例如,为注册表配置的证书)
  # 因为 buildctl 直接拉取令牌而不经过守护进程
  ca=["/etc/config/myca.pem"]
  [[registry."docker.io".keypair]]
    key="/etc/config/key.pem"
    cert="/etc/config/cert.pem"

# 可选的镜像配置可以通过将其定义为注册表来完成。
[registry."yourmirror.local:5000"]
  http = true

# 前端控制
[frontend."dockerfile.v0"]
  enabled = true

[frontend."gateway.v0"]
  enabled = true
  # 如果 allowedRepositories 为空,则允许所有网关源。
  # 否则,仅允许列出的仓库作为网关源。
  # 
  # 注意:仅比较仓库名称(不带标签)。
  #
  # 示例:
  # allowedRepositories = [ "docker-registry.wikimedia.org/repos/releng/blubber/buildkit" ]
  allowedRepositories = []

[system]
  # buildkit 扫描支持的模拟平台变化的频率
  platformsCacheMaxAge = "1h"
  # maxRegistryConcurrency 设置每个注册表的最大并发连接数
  # 。如果未设置,则使用默认并发限制。
  maxRegistryConcurrency = 4
  # sessionAuthTimeout 设置与 buildx 客户端会话的守护进程端身份验证
  # 往返的超时时间(解析凭据和
  # 从会话获取身份验证令牌)。可以是持续时间字符串
  # (例如 "60s")或被视为秒的裸整数。如果未设置,则使用默认
  # 60 秒的超时。零或更小的值完全禁用超时
  # 。
  sessionAuthTimeout = "60s"

# GitHub Actions 后端的可选签名缓存配置
# [cache.gha.sign]
#   # 对 stdin 中的有效负载进行签名并将签名输出到 stdout 的命令。
#   # 通常您希望 cosign 生成签名字节。
#   command = ""
#
# [cache.gha.verify]
#   required = false
#
# [cache.gha.verify.policy]
#   timestampThreshold = 1
#   # 如果省略,则要求捆绑包中存在的所有不同透明日志。
#   # 零跳过日志验证,并需要验证的 TSA 时间戳。
#   tlogThreshold = 1
#   # 需要匹配的证书属性。支持简单通配符 (*)。
#   certificateIssuer = ""
#   subjectAlternativeName = ""
#   buildSignerURI = ""
```
