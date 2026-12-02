---
title: Compose 文件的信任模型
description: 了解 Docker Compose 如何将 Compose 文件视为受信任的输入，
  以及在使用非你编写的文件时这意味着什么。
---

# Compose 文件的信任模型

Docker Compose 将每个 Compose 文件视为受信任的输入。当 Compose 文件
请求提升的权限、主机文件系统访问或任何其他
配置时，Compose 会按原样应用它。这与
直接向 `docker run` 传递标志的行为相同。

这意味着你运行的任何 Compose 文件，无论它位于你的本地
文件系统、Git 仓库还是 OCI 注册表中，都可以完全控制
容器如何与你的主机交互。安全边界不在于文件来自哪里，而在于你是否信任作者。

评估信任意味着要问：谁编写了这个文件？自从你上次审查它以来，它是否有所更改？你是否理解它请求的每一项权限？

## 依赖链

Compose 应用程序可以从多个来源组装。
[`include`](/reference/compose-file/include) 指令导入整个 Compose
文件，而 [`extends`](/reference/compose-file/services#extends) 从另一个文件中的特定服务继承
配置。两者都支持远程
引用并且可以链接：

```text
你的命令
  └─ compose.yaml                                    (本地或远程)
       ├─ services, volumes, networks                (直接配置)
       ├─ include:
       │    └─ oci://registry.example.com/base:v2   (远程依赖)
       │         └─ services, volumes, networks      (间接配置)
       └─ services:
            └─ app:
                 └─ extends:
                      └─ file: oci://registry.example.com/templates:v1
                           └─ service: webapp        (继承的配置)
```

每个级别都具有相同的能力。你检查的顶级文件可能看起来
安全，而嵌套的 `include` 或 `extends` 引入了具有提升
权限、主机绑定挂载或不受信任镜像的服务。这些依赖项也可以
独立更改。危险的设置可以由你从未
看到的嵌套依赖项引入，除非你检查完全解析的输出。

> [!IMPORTANT]
>
> 当配置引用远程源时，Compose 会警告你。在没有
> 理解链中的每个引用的情况下，不要接受此警告。

## 最佳实践

### 检查完整配置

要准确查看 Compose 应用的内容，包括所有解析的 `includes`、
`extends`、合并的覆盖和插值的变量，请使用：

```console
$ docker compose config
```

对于远程引用：

```console
$ docker compose -f oci://registry.example.com/myapp:latest config
```

在运行 `up` 或 `create` 之前审查此输出，特别是当
配置来自你尚未审计的源时。

#### 要注意的字段

Compose 配置对容器如何与
主机交互具有广泛的控制。以下是一个非详尽的
携带安全含义的字段列表，当由不受信任的作者设置时：

| 字段 | 效果 |
|-------|--------|
| `privileged` | 授予容器对主机的完全访问权限 |
| `cap_add` | 添加 Linux 能力，如 `SYS_ADMIN` 或 `NET_RAW` |
| `security_opt` | 配置安全配置文件，包括 seccomp 和 AppArmor |
| `volumes` / 绑定挂载 | 将主机目录挂载到容器中 |
| `network_mode: host` | 共享主机网络堆栈 |
| `pid: host` | 共享主机 PID 命名空间 |
| `devices` | 将主机设备暴露给容器 |
| `image` | 拉取并运行任意容器镜像 |
| `env_file`、`label_file`、`secrets`/`configs`（`file:`）、`include`、`extends` | 从主机读取文件，直接或通过从远程检出解析的符号链接，并可以在配置加载期间显示其内容 |
| `provider` | 当你运行 `up`、`down` 或 `stop` 时，在主机上运行 `provider.type` 命名的二进制文件，在任何容器之外 |

如有疑问，在运行配置之前查找任何不熟悉字段的效果。

与 `volumes` 一样，文件引用字段读取运行 Compose 的用户
可以访问的任何文件，包括通过从远程检出解析的符号链接，并且它们的
内容可以在任何容器启动之前出现在 `docker compose config` 输出中。
Compose 不会将读取限制在项目目录。将 Compose 项目视为
你运行的代码，而不是你检查的数据。

### CI/CD 环境

自动化管道特别敏感，因为它们通常运行时可以访问
凭证、云提供商令牌或 Docker 套接字。

- 避免在自动化管道中引用公共或未经验证的 Compose 配置。
- 通过你的正常代码审查流程来把关更新。
- 尽可能使用只读 Docker 套接字挂载来限制你的风险。

### 将远程引用固定到摘要

标签是可变的，这意味着任何有权推送到注册表的人都可以静默覆盖标签，因此你上周审查的引用今天可能指向不同的内容。

摘要是不可变的。与其通过标签引用，不如固定到摘要。

```yaml
include:
  - oci://registry.example.com/base@sha256:a1b2c3d4...
```

将对固定摘要的任何更新都视为代码更改。确保在更新引用之前审查新内容。

### 其他

- 使用私有注册表：在你的
  组织控制的注册表上托管 OCI 工件。限制谁可以推送到它。
- 审计传递依赖项：检查链中的每个远程 `include` 和 `extends`
  引用，而不仅仅是顶级文件。
- 审查所有 Compose 确认提示：在加载远程 Compose 文件时，
  Compose 会显示插值变量、环境
  值和远程包含的确认提示。在接受之前审查这些。

## 进一步阅读

- [OCI 工件应用程序](/compose/how-tos/oci-artifact)
- [在生产环境中使用 Compose](/compose/how-tos/production)
- [`include` 参考](/reference/compose-file/include)
- [`extends` 参考](/reference/compose-file/services#extends)
- [在 Compose 中管理机密](/compose/how-tos/use-secrets)
