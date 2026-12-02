---
title: Docker Sandboxes SDK 实践指南
description: 使用 TypeScript 版 Docker Sandboxes SDK 构建代理工作流。
---

# Docker Sandboxes SDK 实践指南

使用这些示例将文件传输、进程、存储和其他沙箱操作添加到您的应用程序中。每个示例展示相关的 SDK 调用和一个可展开的完整 TypeScript 示例。

从[入门](/ai/sandboxes-api/get-started)开始运行您的第一个沙箱，或[安装 SDK](/ai/sandboxes-api/install) 在现有项目中使用这些示例。有关 HTTP 操作和请求字段，请参阅 [API 参考](/reference/api/sandboxes/latest/)。

## 入门

在探索单个 SDK 操作之前，先进行身份验证并启动一个 kit。

- [向 Docker 进行身份验证](/ai/sandboxes-api/cookbook/connect-to-cloud-with-a-bearer-token)：交互式登录、使用 Docker 个人访问令牌或从您的应用程序提供访问令牌。
- [运行完整示例](/ai/sandboxes-api/cookbook/run-a-complete-example)：登录、启动 shell kit、打印问候语，并使用一个可运行的程序进行清理。
- [创建您的第一个沙箱](/ai/sandboxes-api/cookbook/create-your-first-sandbox)：启动一个 kit，在其沙箱中运行命令，并检查结果。
- [使用 kit 运行代理](/ai/sandboxes-api/cookbook/add-tools-with-kits)：发现可用的 kit，启动代理沙箱，并在其中运行工作。
- [运行您的第一个命令](/ai/sandboxes-api/cookbook/run-your-first-command)：连接到正在运行的沙箱，在其中运行命令，并区分命令失败退出和调用失败。
- [删除云沙箱](/ai/sandboxes-api/cookbook/delete-a-cloud-sandbox)：删除您已读取的沙箱并等待它消失，可以选择覆盖基于其当前状态的拒绝。

## 在沙箱中工作

将正在运行的沙箱用于命令、项目文件和 Web 应用程序。

- [在云沙箱中运行交互式 shell](/ai/sandboxes-api/cookbook/run-an-interactive-shell-in-a-cloud-sandbox)：在伪终端上启动 shell，通过一个连接发送输入并读取其输出，再次连接并获取服务保留的输出，然后停止它。
- [将文件复制到云沙箱](/ai/sandboxes-api/cookbook/copy-a-file-into-a-cloud-sandbox)：在正在运行的云沙箱内创建目录，从内存将一个文件写入其中，并读取写入报告的大小。
- [从沙箱读取文件](/ai/sandboxes-api/cookbook/read-files-out-of-a-sandbox)：列出正在运行的云沙箱中的目录，将文件下载到内存中，然后在其中移动或删除路径。
- [从云沙箱暴露端口](/ai/sandboxes-api/cookbook/expose-a-port-from-a-cloud-sandbox)：发布云沙箱内程序监听的 TCP 端口，读取到达它的 URL，列出沙箱发布的端口，并撤回发布。
- [停止和重启沙箱](/ai/sandboxes-api/cookbook/stop-and-restart-a-sandbox)：停止正在运行的沙箱而不删除它，等待停止完成，并在需要时再次启动同一个沙箱。
- [您的工作负载启动时拥有什么](/ai/sandboxes-api/cookbook/what-your-workload-starts-with)：读取沙箱中每个命令启动时的环境变量，并查看当两个来源设置相同名称时哪个胜出。
- [运行产生实际输出的东西](/ai/sandboxes-api/cookbook/run-something-that-produces-real-output)：在返回命令完成时捕获输出的调用和在运行时读取输出的进程之间进行选择。

## 打包和状态

为以后的工作保留环境或其状态。

- [注册和管理镜像](/ai/sandboxes-api/cookbook/register-and-manage-an-image)：向 Cloud Sandboxes 注册镜像，获取推送其内容的目标，检查何时准备就绪，列出您的镜像，并删除不再需要的镜像。
- [快照和分叉沙箱](/ai/sandboxes-api/cookbook/snapshot-and-fork-a-sandbox)：将正在运行的沙箱的状态捕获为快照，然后从该快照启动新沙箱。

## 安全和策略

为代理提供所需的访问权限，而无需在应用程序代码中嵌入凭据。

- [控制沙箱可以访问的内容](/ai/sandboxes-api/cookbook/control-what-a-sandbox-can-reach)：将您账户的网络策略附加到新沙箱，读取服务强制执行的策略，并查看它允许或阻止了哪些目标。
- [管理云密钥](/ai/sandboxes-api/cookbook/manage-cloud-secrets)：将令牌存储为存储的密钥，列出您密钥的元数据，替换令牌，并删除密钥。
- [为沙箱提供 MCP 网关](/ai/sandboxes-api/cookbook/give-a-sandbox-an-mcp-gateway)：在启动 kit 时配置 MCP 工具，然后检查、授权和管理网关。
- [为云沙箱添加 Docker 凭据](/ai/sandboxes-api/cookbook/add-a-docker-credential-for-cloud-sandboxes)：将 Docker OIDC 身份令牌交换为服务为您的沙箱存储的凭据。
- [将存储的密钥放入沙箱](/ai/sandboxes-api/cookbook/get-a-stored-secret-into-a-sandbox)：存储一次凭据，然后在创建沙箱时传递其资源名称，以便沙箱以附加该密钥启动。
- [管理网络策略](/ai/sandboxes-api/cookbook/manage-network-policies)：通过 SDK 创建、读取、更新和删除个人网络策略。

## 连接和配置

选择不同的镜像、控制生命周期，或连接额外的存储和客户端。

- [运行您自己的容器镜像](/ai/sandboxes-api/cookbook/run-your-own-container-image)：从您指定的仓库中的容器镜像启动沙箱，而不是从托管镜像启动。
- [保持云沙箱运行](/ai/sandboxes-api/cookbook/keep-a-cloud-sandbox-running)：选择沙箱的生命周期以及结束时会发生什么，然后在截止日期之前续期生命周期。
- [附加持久存储](/ai/sandboxes-api/cookbook/attach-persistent-storage)：创建卷，将其挂载到新沙箱中以便其数据比沙箱存在更久，并在不再需要时删除卷。
- [获取 SSH 证书](/ai/sandboxes-api/cookbook/get-an-ssh-certificate)：让服务为一个沙箱签署您的 SSH 公钥，并返回您的 SSH 客户端需要的主机、端口、用户名和主机密钥。
- [获取镜像拉取 URL](/ai/sandboxes-api/cookbook/get-image-pull-urls)：获取托管镜像的清单详细信息和短期下载 URL，以便仓库工具可以拉取其内容。
- [让停止的沙箱按需恢复](/ai/sandboxes-api/cookbook/let-a-stopped-sandbox-resume-on-demand)：在创建时选择停止的云沙箱是否在请求到达其发布端口之一时自行启动，然后读取生效的设置。

## 请求和响应

有意识地处理请求选项和失败。

- [处理错误和降级](/ai/sandboxes-api/cookbook/handle-errors-and-degradation)：区分 API 拒绝、失败的沙箱转换和非零命令退出，并读取每个携带的代码和详细信息。
- [重试而不创建重复](/ai/sandboxes-api/cookbook/retry-without-creating-duplicates)：在一个请求 ID 下重试沙箱或进程创建，这样无法解释的失败永远不会留下两个副本。
- [分页和过滤列表](/ai/sandboxes-api/cookbook/page-through-and-filter-lists)：使用 SDK 的迭代器遍历列表的每一页，并使用过滤器和排序在服务器上缩小列表范围。
- [发送 API 接受的值](/ai/sandboxes-api/cookbook/send-values-the-api-accepts)：构建持续时间、计数和标志含义符合您意图的创建请求，然后读取服务确定的值。
- [在限制范围内工作](/ai/sandboxes-api/cookbook/work-within-the-limits)：选择支持的计算规格，了解账户配额，并处理拒绝而不进行无限重试。

## 长时间运行的工作

在连接丢失时继续工作或协调多个沙箱。

- [找到您跟丢的进程](/ai/sandboxes-api/cookbook/find-a-process-you-lost-track-of)：通过创建时给它的会话标签查找正在运行的进程，然后从其自己报告发布的恢复点获取其输出。
- [克隆云沙箱](/ai/sandboxes-api/cookbook/clone-a-cloud-sandbox)：读取正在运行的沙箱是如何配置的，然后使用相同的镜像和环境创建第二个沙箱。
- [跨多个沙箱运行工作](/ai/sandboxes-api/cookbook/run-work-across-many-sandboxes)：在您持有的每个正在运行的沙箱上运行一个命令，一次运行有限数量，并在某些失败时读取每个沙箱的一个答案。
- [当端点移动时恢复](/ai/sandboxes-api/cookbook/recover-when-the-endpoint-moves)：再次读取沙箱以了解其当前端点，然后通过为该端点构建的连接运行一个命令。
