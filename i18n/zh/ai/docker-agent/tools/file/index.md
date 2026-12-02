---
title: 文件工具
description: 读取、写入和编辑单个文件。
---

# 文件工具

_读取、写入和编辑单个文件，不暴露目录或搜索操作。_

## 概述

文件工具集是[文件系统工具集](/ai/docker-agent/tools/filesystem/)的一个聚焦子集。它复用文件系统实现，仅暴露以下工具：

| 工具 | 描述 |
| --- | --- |
| `read_file` | 读取整个文件或选定的行范围。支持文本和图像。 |
| `write_file` | 创建文件或完全覆盖现有文件。 |
| `edit_file` | 对现有文件应用一个或多个精确的文本替换。 |

当智能体需要处理已知文件但不应列出目录、构建目录树、搜索文件内容或创建和删除目录时，使用此工具集。

## 配置

```yaml
toolsets:
  - type: file
```

文件工具集支持文件系统工具集的路径和编辑选项：

| 属性 | 类型 | 默认 | 描述 |
| --- | --- | --- | --- |
| `post_edit` | array | `[]` | 在 `write_file` 或 `edit_file` 匹配路径后运行的命令。 |
| `allow_list` | array | `[]` | 工具可以访问的目录。空表示不受限制。 |
| `deny_list` | array | `[]` | 工具不得访问的目录。优先于 `allow_list`。 |

路径相对于智能体的工作目录解析。主目录展开、绝对路径、访问控制、符号链接保护、编辑后钩子和 `.agentsignore` 处理的行为与[文件系统工具集](/ai/docker-agent/tools/filesystem/)中记录的完全相同。

```yaml
toolsets:
  - type: file
    allow_list:
      - "."
    deny_list:
      - ".env"
    post_edit:
      - path: "*.go"
        cmd: "gofmt -w ${file}"
```
