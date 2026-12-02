---
title: docker buildx history logs
description: 打印构建记录的日志
---

# docker buildx history logs

**描述：** 打印构建记录的日志

**用法：** `docker buildx history logs [OPTIONS] [REF]`

## 描述

打印已完成构建的日志。输出以与 `--progress=plain` 相同的格式显示，显示每个步骤的完整日志。

默认情况下，这会显示当前构建器上最近构建的日志。

您还可以使用偏移量指定较早的构建。例如：

- `^1` 显示最近构建之前的构建的日志
- `^2` 显示倒数第二个构建的日志

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--progress` | `plain` | 设置进度输出类型（plain、rawjson、tty） |

## 示例

### 打印最近构建的日志

```console
$ docker buildx history logs
#1 [internal] load build definition from Dockerfile
#1 transferring dockerfile: 31B done
#1 DONE 0.0s
#2 [internal] load .dockerignore
#2 transferring context: 2B done
#2 DONE 0.0s
...
```

默认情况下，这会显示当前构建器上最近构建的日志。

### 打印特定构建的日志

要打印特定构建的日志，请使用构建 ID 或偏移量：

```console
# 使用构建 ID
docker buildx history logs qu2gsuo8ejqrwdfii23xkkckt

# 或使用相对偏移量
docker buildx history logs ^1
```

### 设置进度输出类型 (--progress) {#progress}

```console
$ docker buildx history logs ^1 --progress rawjson
{"id":"buildx_step_1","status":"START","timestamp":"2024-05-01T12:34:56.789Z","detail":"[internal] load build definition from Dockerfile"}
{"id":"buildx_step_1","status":"COMPLETE","timestamp":"2024-05-01T12:34:57.001Z","duration":212000000}
...
```
