---
title: docker buildx dap build
description: 启动构建
---

# docker buildx dap build

**描述：** 启动构建

**用法：** `docker buildx dap build [OPTIONS] PATH | URL | -`

## 描述

使用[调试适配器协议](https://microsoft.github.io/debug-adapter-protocol/overview)启动调试会话，以与调试器 UI 通信。

参数与 `build` 相同

> [!NOTE]
> 如果需要，`buildx dap build` 命令可能会在未来接收向后不兼容的功能。我们正在寻求有关改进命令和进一步扩展功能的反馈。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--add-host` |  | 添加自定义主机到 IP 映射（格式：`host:ip`） |
| `--allow` |  | 允许额外的特权授权（例如 `network.host`、`security.insecure`、`device`、`buildx.local.delete`） |
| `--annotation` |  | 向镜像添加注释 |
| `--attest` |  | 证明参数（格式：`type=sbom,generator=image`） |
| `--build-arg` |  | 设置构建时变量 |
| `--build-context` |  | 附加构建上下文（例如 name=path） |
| `--cache-from` |  | 外部缓存源（例如 `user/app:cache`、`type=local,src=path/to/dir`） |
| `--cache-to` |  | 缓存导出目标（例如 `user/app:cache`、`type=local,dest=path/to/dir`） |
| `--call` | `build` | 设置评估构建的方法（`check`、`outline`、`targets`） |
| `--cgroup-parent` |  | 为构建期间的 `RUN` 指令设置父 cgroup |
| `--check` |  | `--call=check` 的简写 |
| `-f`, `--file` |  | Dockerfile 的名称（默认：`PATH/Dockerfile`） |
| `--iidfile` |  | 将镜像 ID 写入文件 |
| `--label` |  | 为镜像设置元数据 |
| `--load` |  | `--output=type=docker` 的简写 |
| `--metadata-file` |  | 将构建结果元数据写入文件 |
| `--network` |  | 为构建期间的 `RUN` 指令设置网络模式 |
| `--no-cache` |  | 构建镜像时不使用缓存 |
| `--no-cache-filter` |  | 不缓存指定的阶段 |
| `-o`, `--output` |  | 输出目标（格式：`type=local,dest=path`） |
| `--platform` |  | 设置构建的目标平台 |
| `--policy` |  | 策略配置（格式：`filename=path[,filename=path][,reset=true\|false][,disabled=true\|false][,strict=true\|false][,log-level=level]`） |
| `--progress` | `auto` | 设置进度输出类型（`auto`、`none`、`plain`、`quiet`、`rawjson`、`tty`）。使用 plain 显示容器输出 |
| `--provenance` |  | `--attest=type=provenance` 的简写 |
| `--pull` |  | 始终尝试拉取所有引用的镜像 |
| `--push` |  | `--output=type=registry,unpack=false` 的简写 |
| `-q`, `--quiet` |  | 抑制构建输出并在成功时打印镜像 ID |
| `--resource` |  | 构建容器的资源限制（格式：`memory=2g`、`cpu-quota=50000`） |
| `--sbom` |  | `--attest=type=sbom` 的简写 |
| `--secret` |  | 向构建公开的密钥（格式：`id=mysecret[,src=/local/secret]`） |
| `--shm-size` |  | 构建容器的共享内存大小 |
| `--ssh` |  | 向构建公开的 SSH 代理套接字或密钥（格式：`default\|<id>[=<socket>\|<key>[,<key>]]`） |
| `-t`, `--tag` |  | 镜像标识符（格式：`[registry/]repository[:tag]`） |
| `--target` |  | 设置要构建的目标构建阶段 |
| `--ulimit` |  | Ulimit 选项 |

## 示例

### 启动请求参数 {#launch-config}

支持以下[启动请求参数](https://microsoft.github.io/debug-adapter-protocol/specification#Requests_Launch)。这些作为 JSON 主体的一部分作为启动请求的一部分发送。

| 名称                | 类型          | 默认值       | 描述                                                                  |
|:--------------------|:--------------|:-------------|:-----------------------------------------------------------------------------|
| `dockerfile`        | `string`      | `Dockerfile` | Dockerfile 的名称                                                       |
| `contextPath`       | `string`      | `.`          | 设置构建的上下文路径（通常是第一个位置参数）  |
| `target`            | `string`      |              | 设置要构建的目标构建阶段                                          |
| `stopOnEntry`       | `boolean`     | `false`      | 在第一条指令处停止                                                |

### 附加参数 {#additional-args}

命令行参数可以像传递给普通构建命令一样传递给调试适配器，它们将设置值。如果存在，启动请求参数将覆盖命令行参数。

调试扩展应在启动配置中包含 `args` 和 `builder` 条目。这些将修改传递给工具调用的二进制文件的参数。`builder` 将在可执行文件之后直接添加 `--builder <arg>`，`args` 将附加到工具调用的末尾。例如，Visual Studio Code 中的启动配置如下：

```json
{
    "args": ["--build-arg", "FOO=AAA"]
    "builder": ["mybuilder"]
}
```

这应该导致调试适配器被调用为 `docker buildx --builder mybuilder dap build --build-arg FOO=AAA`。
