---
title: Docker Sandboxes API v1
description: Docker Sandboxes HTTP API 参考，版本 v1。
---

# Docker Sandboxes API v1

使用此 API 创建沙箱、运行进程、处理文件和管理沙箱资源。可以通过 SDK 从工具包开始，或直接使用此处的 HTTP 操作。

管理请求使用 Authorization bearer 令牌。文件和进程请求发送到 core.endpoint.uri 中的沙箱端点，需要短期作用域端点凭证，而不是管理令牌。SDK 会为您获取该凭证。每个操作还会检查其声明的权限。直接的 Unix 套接字访问使用操作系统的套接字访问控制，而不是 HTTP 身份验证。交互式 WebSocket 操作单独描述其支持的凭证传输方式。

Docker Cloud API 基础 URL 为 https://connect.docker.com/sandboxes。在不删除基础 URL 的路径前缀的情况下附加每个 /v1 路径。对于沙箱端点操作，使用沙箱端点作为基础 URL。

操作列出了它们的成功和错误响应。202 响应表示工作仍在进行中；读取资源直到它达到预期状态。错误包含稳定的代码、消息和可选的详细信息。检查代码以及 HTTP 状态。

当操作需要时，在 If-Match 中发送当前 ETag。接受 Idempotency-Key 的操作使用该 HTTP 头来标识重试：相同的键和负载返回第一个结果；不同的负载会失败。键至少保留 24 小时。

列表使用 pageSize 和 pageToken。使用 nextPageToken 继续，直到它为空。每个操作都列出了支持的过滤器和排序。资源名称包含不可变标识符；displayName 是标签。64 位整数作为 JSON 字符串返回；输入接受数字或字符串。

## 服务器

- `https://connect.docker.com/sandboxes`：API 基础 URL。在保留此 URL 的路径前缀的同时附加 /v1 路径。

## 操作

完整的请求和响应详细信息请参见 [docs.docker.com](/reference/api/sandboxes/latest/)。

### 文件

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v1/files` | [List 按路径升序列出目录条目。](https://docs.docker.com/reference/api/sandboxes/latest/operations/list/) |
| `DELETE` | `/v1/files` | [Remove 删除路径。](https://docs.docker.com/reference/api/sandboxes/latest/operations/remove/) |
| `GET` | `/v1/files/content` | [ReadFile 通过 HTTP 返回原始文件内容；Stat 公开文件元数据。](https://docs.docker.com/reference/api/sandboxes/latest/operations/readFile/) |
| `PUT` | `/v1/files/content` | [WriteFile 接受带有路径和模式查询参数的原始内容。](https://docs.docker.com/reference/api/sandboxes/latest/operations/writeFile/) |
| `PUT` | `/v1/files/directories` | [Mkdir 创建目录。](https://docs.docker.com/reference/api/sandboxes/latest/operations/mkdir/) |
| `GET` | `/v1/files/download` | [Download 流式传输文件头、字节和每个文件的错误。](https://docs.docker.com/reference/api/sandboxes/latest/operations/download/) |
| `POST` | `/v1/files/move` | [Move 重命名或移动路径。](https://docs.docker.com/reference/api/sandboxes/latest/operations/move/) |
| `GET` | `/v1/files/stat` | [Stat 读取一个路径的元数据。](https://docs.docker.com/reference/api/sandboxes/latest/operations/stat/) |
| `POST` | `/v1/files/upload` | [Upload 流式传输一个或多个文件。](https://docs.docker.com/reference/api/sandboxes/latest/operations/upload/) |

### 凭证

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `POST` | `/v1/identity/exchange` | [ExchangeDockerCredential 为经过身份验证的所有者一次性消费身份令牌。](https://docs.docker.com/reference/api/sandboxes/latest/operations/exchangeDockerCredential/) |

### 镜像

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v1/images` | [ListImages 列出调用者所有者作用域中的镜像。](https://docs.docker.com/reference/api/sandboxes/latest/operations/listImages/) |
| `POST` | `/v1/images` | [CreateImage 注册推送的 OCI 内容或从快照或沙箱派生的磁盘内容。](https://docs.docker.com/reference/api/sandboxes/latest/operations/createImage/) |
| `GET` | `/v1/images/{image}` | [GetImage 通过资源名称读取一个镜像。](https://docs.docker.com/reference/api/sandboxes/latest/operations/getImage/) |
| `DELETE` | `/v1/images/{image}` | [DeleteImage 删除镜像；删除已不存在的镜像会成功。](https://docs.docker.com/reference/api/sandboxes/latest/operations/deleteImage/) |
| `GET` | `/v1/images/{image}/pull-spec` | [GetImagePullSpec 通过注册表传输支持返回短期拉取材料。](https://docs.docker.com/reference/api/sandboxes/latest/operations/getImagePullSpec/) |

### MCP 网关

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v1/mcp-servers/{mcpServer}/authorization` | [GetMcpAuthorization 在 mcp.write 下读取所有者作用域的流程，包括其待处理的 URL。](https://docs.docker.com/reference/api/sandboxes/latest/operations/getMcpAuthorization/) |
| `POST` | `/v1/mcp-servers/{mcpServer}/authorization/authorize` | [AuthorizeMcpServer 为一个命名的上游授权凭证。](https://docs.docker.com/reference/api/sandboxes/latest/operations/authorizeMcpServer/) |
| `GET` | `/v1/sandboxes/{sandbox}/mcp-gateway` | [GetMcpGateway 读取沙箱的网关状态。](https://docs.docker.com/reference/api/sandboxes/latest/operations/getMcpGateway/) |
| `POST` | `/v1/sandboxes/{sandbox}/mcp-gateway/servers` | [AddMcpGatewayServer 向现有的就绪网关添加一个服务器。](https://docs.docker.com/reference/api/sandboxes/latest/operations/addMcpGatewayServer/) |

### 网络策略

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v1/network-policies` | [GetNetworkPolicies 返回同一已安装版本的有效和精确视图。](https://docs.docker.com/reference/api/sandboxes/latest/operations/getNetworkPoliciesInOwnerScope/) |
| `GET` | `/v1/policy-logs` | [ListPolicyLogEntries 列出观察到的策略决策。](https://docs.docker.com/reference/api/sandboxes/latest/operations/listPolicyLogEntriesInOwnerScope/) |
| `GET` | `/v1/sandboxes/{sandbox}/network-policies` | [GetNetworkPolicies 返回同一已安装版本的有效和精确视图。](https://docs.docker.com/reference/api/sandboxes/latest/operations/getNetworkPolicies/) |
| `GET` | `/v1/sandboxes/{sandbox}/policy-logs` | [ListPolicyLogEntries 列出观察到的策略决策。](https://docs.docker.com/reference/api/sandboxes/latest/operations/listPolicyLogEntries/) |

### 进程

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v1/processes` | [ListProcesses 按创建顺序列出进程。](https://docs.docker.com/reference/api/sandboxes/latest/operations/listProcesses/) |
| `POST` | `/v1/processes` | [CreateProcess 启动持久交互式进程并返回其资源名称。](https://docs.docker.com/reference/api/sandboxes/latest/operations/createProcess/) |
| `POST` | `/v1/processes/exec` | [Exec 运行一个命令直到完成。](https://docs.docker.com/reference/api/sandboxes/latest/operations/exec/) |
| `GET` | `/v1/processes/{process}` | [GetProcess 通过其端点作用域资源名称读取一个进程。](https://docs.docker.com/reference/api/sandboxes/latest/operations/getProcess/) |
| `GET` | `/v1/processes/{process}/interact` | [Interact 将路径中的完整进程名称绑定到第一个 Attach 帧。](https://docs.docker.com/reference/api/sandboxes/latest/operations/interact/) |
| `GET` | `/v1/processes/{process}/output` | [ReadOutput 在 stream_sequence 之后返回一页保留的输出，这是 Interact 恢复的相同游标，因此 REST 客户端可以读取进程打印的内容。](https://docs.docker.com/reference/api/sandboxes/latest/operations/readOutput/) |
| `POST` | `/v1/processes/{process}/signal` | [Signal 向现有进程发送一个信号。](https://docs.docker.com/reference/api/sandboxes/latest/operations/signal/) |

### 沙箱

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v1/sandboxes` | [ListSandboxes 列出调用者所有者作用域中的沙箱。](https://docs.docker.com/reference/api/sandboxes/latest/operations/listSandboxes/) |
| `POST` | `/v1/sandboxes` | [CreateSandbox 允许创建沙箱。](https://docs.docker.com/reference/api/sandboxes/latest/operations/createSandbox/) |
| `GET` | `/v1/sandboxes/{sandbox}` | [GetSandbox 通过资源名称读取一个沙箱。](https://docs.docker.com/reference/api/sandboxes/latest/operations/getSandbox/) |
| `DELETE` | `/v1/sandboxes/{sandbox}` | [DeleteSandbox 在工作仍在进行时返回正在删除的资源，或在缺失时返回空消息。](https://docs.docker.com/reference/api/sandboxes/latest/operations/deleteSandbox/) |
| `PATCH` | `/v1/sandboxes/{sandbox}` | [UpdateSandbox 仅在观察到的 etag 下更改显示标签。](https://docs.docker.com/reference/api/sandboxes/latest/operations/updateSandbox/) |
| `POST` | `/v1/sandboxes/{sandbox}/endpoint-credentials` | [CreateEndpointCredential 授予对一个沙箱端点的短期访问权限。](https://docs.docker.com/reference/api/sandboxes/latest/operations/createEndpointCredential/) |
| `GET` | `/v1/sandboxes/{sandbox}/ports` | [ListPorts 列出一个沙箱当前发布的端口。](https://docs.docker.com/reference/api/sandboxes/latest/operations/listPorts/) |
| `POST` | `/v1/sandboxes/{sandbox}/ports` | [CreatePort 使一个沙箱端口在沙箱外部可访问。](https://docs.docker.com/reference/api/sandboxes/latest/operations/createPort/) |
| `GET` | `/v1/sandboxes/{sandbox}/ports/{port}` | [GetPort 通过资源名称读取一个已发布的端口。](https://docs.docker.com/reference/api/sandboxes/latest/operations/getPort/) |
| `DELETE` | `/v1/sandboxes/{sandbox}/ports/{port}` | [DeletePort 撤销一个已发布的端口。](https://docs.docker.com/reference/api/sandboxes/latest/operations/deletePort/) |
| `POST` | `/v1/sandboxes/{sandbox}/renew-timeout` | [RenewSandboxTimeout 在支持超时续订时设置 TTL。](https://docs.docker.com/reference/api/sandboxes/latest/operations/renewSandboxTimeout/) |
| `POST` | `/v1/sandboxes/{sandbox}/ssh-certificates` | [IssueSSHCert 为沙箱 SSH 访问签署调用者持有的公钥。](https://docs.docker.com/reference/api/sandboxes/latest/operations/issueSSHCert/) |
| `POST` | `/v1/sandboxes/{sandbox}/start` | [StartSandbox 启动已停止的沙箱；保留内存的后端会恢复它。](https://docs.docker.com/reference/api/sandboxes/latest/operations/startSandbox/) |
| `POST` | `/v1/sandboxes/{sandbox}/stop` | [StopSandbox 停止正在运行的沙箱；宣传内存保留的后端会将其休眠。](https://docs.docker.com/reference/api/sandboxes/latest/operations/stopSandbox/) |

### 快照

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `POST` | `/v1/sandboxes/{sandbox}/snapshots` | [CreateSnapshot 检查点正在运行的沙箱；已停止的源会被拒绝。](https://docs.docker.com/reference/api/sandboxes/latest/operations/createSnapshot/) |
| `GET` | `/v1/snapshots` | [ListSnapshots 列出调用者所有者作用域中的快照。](https://docs.docker.com/reference/api/sandboxes/latest/operations/listSnapshots/) |
| `GET` | `/v1/snapshots/{snapshot}` | [GetSnapshot 通过资源名称读取一个快照。](https://docs.docker.com/reference/api/sandboxes/latest/operations/getSnapshot/) |
| `DELETE` | `/v1/snapshots/{snapshot}` | [DeleteSnapshot 删除快照；删除已不存在的快照会成功。](https://docs.docker.com/reference/api/sandboxes/latest/operations/deleteSnapshot/) |
| `POST` | `/v1/snapshots/{snapshot}/restore` | [RestoreSnapshot 从快照派生新的沙箱。](https://docs.docker.com/reference/api/sandboxes/latest/operations/restoreSnapshot/) |

### 密钥

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v1/secrets` | [ListSecrets 列出调用者所有者作用域中的密钥元数据。](https://docs.docker.com/reference/api/sandboxes/latest/operations/listSecrets/) |
| `POST` | `/v1/secrets` | [CreateSecret 存储新的密钥材料。](https://docs.docker.com/reference/api/sandboxes/latest/operations/createSecret/) |
| `GET` | `/v1/secrets/{secret}` | [GetSecret 读取一个密钥的元数据；永远不会返回材料。](https://docs.docker.com/reference/api/sandboxes/latest/operations/getSecret/) |
| `PUT` | `/v1/secrets/{secret}` | [UpdateSecret 替换密钥元数据和材料。](https://docs.docker.com/reference/api/sandboxes/latest/operations/updateSecret/) |
| `DELETE` | `/v1/secrets/{secret}` | [DeleteSecret 删除密钥；删除已不存在的密钥会成功。](https://docs.docker.com/reference/api/sandboxes/latest/operations/deleteSecret/) |

### 卷

| 方法 | 路径 | 摘要 |
|--------|------|---------|
| `GET` | `/v1/volumes` | [ListVolumes 列出调用者所有者作用域中的卷。](https://docs.docker.com/reference/api/sandboxes/latest/operations/listVolumes/) |
| `POST` | `/v1/volumes` | [CreateVolume 创建持久卷。](https://docs.docker.com/reference/api/sandboxes/latest/operations/createVolume/) |
| `GET` | `/v1/volumes/{volume}` | [GetVolume 通过资源名称读取一个卷。](https://docs.docker.com/reference/api/sandboxes/latest/operations/getVolume/) |
| `DELETE` | `/v1/volumes/{volume}` | [DeleteVolume 删除卷；删除已不存在的卷会成功。](https://docs.docker.com/reference/api/sandboxes/latest/operations/deleteVolume/) |
