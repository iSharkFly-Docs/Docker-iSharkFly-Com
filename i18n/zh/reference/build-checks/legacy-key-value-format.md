---
title: LegacyKeyValueFormat
description: 不应使用带有空格分隔符的旧版键/值格式
---

# LegacyKeyValueFormat

## 输出

```text
"ENV key=value" should be used instead of legacy "ENV key value" format
```

## 描述

在 Dockerfile 中声明环境变量和构建参数的正确格式是 `ENV key=value` 和 `ARG key=value`,其中变量名(`key`)和值(`value`)由等号(`=`)分隔。
历史上,Dockerfile 也支持键和值之间使用空格分隔(例如 `ARG key value`)。这种旧版格式已弃用,您应该只使用带等号的格式。

## 示例

❌ 错误: 使用空格分隔变量键和值。

```dockerfile
FROM alpine
ARG foo bar
```

✅ 正确: 使用等号分隔键和值。

```dockerfile
FROM alpine
ARG foo=bar
```

❌ 错误: 多行变量声明使用空格分隔符。

```dockerfile
ENV DEPS \
    curl \
    git \
    make
```

✅ 正确: 使用等号并用引号包裹值。

```dockerfile
ENV DEPS="\
    curl \
    git \
    make"
```

> [!NOTE]
> 在将多行旧版语法转换为现代 `key=value` 格式时,请注意前导空格。在旧版格式中,续行上的前导空格包含在值中。在带引号值的现代格式中,引号内的前导空格也会被保留。如果您不希望值中有前导空格,请确保在重写为新格式时删除它:
>
> ```dockerfile
> ENV DEPS="\
> curl \
> git \
> make"
> ```
