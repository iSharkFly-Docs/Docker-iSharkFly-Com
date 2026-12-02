---
title: 脚本工具
description: 将自定义 shell 脚本定义为带类型参数的命名工具。
---

# 脚本工具

_将自定义 shell 脚本定义为带类型参数的命名工具。_

## 概述

脚本工具允许您将自定义 shell 脚本定义为命名工具。与智能体编写命令的通用 [shell 工具](/ai/docker-agent/tools/shell/)不同，脚本工具执行预定义的命令——非常适合暴露安全的、范围明确的操作，带有描述性名称。

## 配置

### 简单脚本

```yaml
toolsets:
  - type: script
    shell:
      run_tests:
        cmd: task test
        description: 运行项目测试套件
      lint:
        cmd: task lint
        description: 运行 linter
```

### 带参数的脚本

使用 `${param}` 插值和 JSON Schema 定义类型化参数：

```yaml
toolsets:
  - type: script
    shell:
      deploy:
        cmd: ./scripts/deploy.sh ${env}
        description: 部署到环境
        args:
          env:
            type: string
            enum: [staging, production]
        required: [env]
```

## 属性

| 属性                          | 类型   | 描述                                                |
| --------------------------------- | ------ | ---------------------------------------------------------- |
| `shell.<name>.cmd`                | string | 要执行的 Shell 命令（支持 `${arg}` 插值） |
| `shell.<name>.description`        | string | 显示给模型的描述                             |
| `shell.<name>.args`               | object | 参数定义（JSON Schema 属性）             |
| `shell.<name>.required`           | array  | 必需参数名称                                   |
| `shell.<name>.env`                | object | 此脚本的环境变量                      |
| `shell.<name>.working_dir`        | string | 脚本执行的工作目录                     |

> [!TIP]
> **Script vs. Shell**
>
> 当智能体需要运行任意命令时使用 [shell 工具](/ai/docker-agent/tools/shell/)。当您想暴露带有清晰名称和类型化参数的特定预定义操作时使用脚本工具——给智能体更少的自由但更多的安全性。
