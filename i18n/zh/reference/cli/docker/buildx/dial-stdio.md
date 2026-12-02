---
title: docker buildx dial-stdio
description: 将当前 stdio 流代理到构建器实例
---

# docker buildx dial-stdio

**描述：** 将当前 stdio 流代理到构建器实例

**用法：** `docker buildx dial-stdio`

## 描述

dial-stdio 使用命令的 stdin 和 stdout 流代理到配置的构建器实例。它不是供人类使用的，而是供希望通过 BuildKit API 与构建器实例交互的其他工具使用。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--platform` |  | 目标平台：用于节点选择 |
| `--progress` | `none` | 设置进度输出类型（`auto`、`plain`、`rawjson`、`tty`）。使用 plain 显示容器输出 |

## 示例

使用 dial-stdio 命令连接 buildkit 客户端的示例 go 程序。这仅用于示例，可能不适合生产使用。

```go
client.New(ctx, "", client.WithContextDialer(func(context.Context, string) (net.Conn, error) {
    c1, c2 := net.Pipe()
    cmd := exec.Command("docker", "buildx", "dial-stdio")
    cmd.Stdin = c1
    cmd.Stdout = c1

    if err := cmd.Start(); err != nil {
        c1.Close()
        c2.Close()
        return nil, err
    }

    go func() {
        cmd.Wait()
        c2.Close()
    }()

    return c2
}))
```
