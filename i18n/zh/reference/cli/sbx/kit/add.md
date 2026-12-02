---
title: sbx kit add
description: 向沙箱添加混入
---

# sbx kit add

**描述：** 向沙箱添加混入

**用法：** `sbx kit add SANDBOX REFERENCE [flags]`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在用于测试和反馈，因为其功能或设计可能会在版本之间更改而不另行通知，或者在未来版本中完全移除。

## 描述

向现有沙箱添加混入制品。

沙箱的容器会使用新工具包附加到其原始工具包列表中重新创建，在交换过程中保留工具包拥有的卷（例如代理会话状态）。工作区数据不受影响：绑定挂载的沙箱保留其主机端挂载；--clone 沙箱通过重新附加到交换容器的命名工作区卷保留其容器内工作树。

沙箱必须已存在，并且必须使用重新创建感知标签创建（在 kit-add 重新创建功能发布之前创建的沙箱将被拒绝并显示明确的错误）。引用可以是本地目录、ZIP 文件路径、OCI 注册表引用或 git 仓库。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--kit-arg` |  | **实验性** 工具包声明的参数值，格式为 name=value（适用于所有工具包）或 kit.name=value（适用于一个）（可重复） |
| `--kit-args-file` |  | **实验性** name=value 工具包参数文件，每行一个（可重复）；--kit-arg 覆盖 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
# 向沙箱添加本地混入目录
sbx kit add my-sandbox ./mcp-postgres/

# 从 ZIP 文件添加工具包
sbx kit add my-sandbox ./mcp-postgres.zip

# 从 OCI 注册表添加工具包
sbx kit add my-sandbox ghcr.io/myorg/mcp-postgres:1.0

# 从 git 仓库添加工具包
sbx kit add my-sandbox git+https://github.com/org/kits.git#dir=mcp-postgres

# 添加参数化工具包
sbx kit add my-sandbox ./mcp-postgres/ --kit-arg host=db.internal
```
