---
title: sbx port ls
description: 列出已发布端口
---

# sbx port ls

**描述：** 列出已发布端口

**用法：** `sbx port ls SANDBOX [flags]`

## 描述

列出沙箱的已发布端口。

沙箱在停止时保留其已发布端口，并在下次启动时再次绑定它们。保留但未绑定的端口（如已停止沙箱的所有端口）被列为非活动。主机地址或主机端口是在绑定时选择的非活动端口在此之前不显示任何内容。

使用 --cloud：
列出由 ID（sbx_*）或名称指定的云沙箱的暴露端口，每个端口都带有其可公开访问的 URL。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--format` |  | 输出格式：table、json 或 yaml |
| `--json` |  | 以 JSON 格式输出 |

## 全局选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--cloud` |  | 调度到 Docker Cloud Sandboxes API 而非本地 sandboxd（越来越多的命令支持此选项 - 运行 'sbx --cloud --help' 查看当前列表） |
| `-D`, `--debug` |  | 启用调试日志 |
| `--no-input` |  | 从不提示；需要回答的命令将失败并显示要运行的命令 |

## 示例

```console
sbx port ls my-sandbox

# 机器可读输出
sbx port ls my-sandbox --format json
```
