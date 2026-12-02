---
title: sbx skills
description: 管理沙箱中可用的技能
---

# sbx skills

**描述：** 管理沙箱中可用的技能

**用法：** `sbx skills COMMAND`

> [!NOTE]
> **实验性**
>
> 此命令是实验性的。实验性功能旨在进行测试和反馈，因为其功能或设计可能在版本之间发生变化而不发出警告，或者可能在将来的版本中完全删除。

## 描述

管理 Docker Sandboxes 中代理可用的技能。

技能默认在沙箱间共享：存储的条目以只读方式链接到代理的技能目录，该目录保持可写，以便工具包可以在旁边安装技能。链接发生在容器启动时，因此编辑现有技能通过链接立即生效，而添加存储条目只有在下次启动时才会到达正在运行的沙箱。移除一个会立即生效：运行中沙箱中的链接立即停止解析，下次启动会清除陈旧的链接。创建沙箱时使用 --skills=off 可选择退出，或使用 --skills=readwrite 将存储挂载到该目录，以便沙箱自己的写入被共享。

## 命令

| 命令 | 描述 |
|---------|-------------|
| [`sbx skills add`](/reference/cli/sbx/skills/add) | **实验性** 从 Git 仓库添加技能 |
| [`sbx skills import`](/reference/cli/sbx/skills/import) | **实验性** 从支持的代理目录导入技能 |
| [`sbx skills ls`](/reference/cli/sbx/skills/ls) | **实验性** 列出已安装的技能 |
| [`sbx skills rm`](/reference/cli/sbx/skills/rm) | **实验性** 移除已安装的技能 |
| [`sbx skills update`](/reference/cli/sbx/skills/update) | **实验性** 更新从仓库添加的技能 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |
