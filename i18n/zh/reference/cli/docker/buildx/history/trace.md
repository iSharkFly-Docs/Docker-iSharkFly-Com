---
title: docker buildx history trace
description: 显示构建记录的 OpenTelemetry 追踪
---

# docker buildx history trace

**描述：** 显示构建记录的 OpenTelemetry 追踪

**用法：** `docker buildx history trace [OPTIONS] [REF]`

## 描述

查看已完成构建的 OpenTelemetry 追踪。此命令将追踪加载到 Jaeger UI 查看器中，并在浏览器中打开它。

这有助于分析构建性能、步骤计时和内部执行流程。

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--addr` | `127.0.0.1:0` | 绑定 UI 服务器的地址 |
| `--compare` |  | 与另一个构建记录进行比较 |

## 示例

### 打开最近构建的 OpenTelemetry 追踪

此命令启动一个临时 Jaeger UI 服务器，并打开默认浏览器以查看追踪。

```console
docker buildx history trace
```

### 打开特定构建的追踪

```console
# 使用构建 ID
docker buildx history trace qu2gsuo8ejqrwdfii23xkkckt

# 或使用相对偏移
docker buildx history trace ^1
```

### 在特定端口上运行 Jaeger UI (--addr) {#addr}

```console
# 使用构建 ID
docker buildx history trace qu2gsuo8ejqrwdfii23xkkckt --addr 127.0.0.1:16686

# 或使用相对偏移
docker buildx history trace ^1 --addr 127.0.0.1:16686
```

### 比较两个构建追踪 (--compare) {#compare}

通过名称比较两个特定构建：

```console
# 使用构建 ID
docker buildx history trace --compare=qu2gsuo8ejqrwdfii23xkkckt qsiifiuf1ad9pa9qvppc0z1l3

# 或使用单个相对偏移
docker buildx history trace --compare=^1
```

当您使用 `--compare` 的单个引用时，它会将该构建与最新构建进行比较。
