---
title: 插值
description: 使用插值语法在 Docker Compose 文件中替换环境变量。
---

# 插值

Compose 文件中的值可以由变量设置并在运行时插值。Compose 文件使用类似 Bash 的语法 `${VARIABLE}`。支持 `$VARIABLE` 和 `${VARIABLE}` 语法。

对于大括号表达式,支持以下格式:
- 直接替换
  - `${VAR}` -> `VAR` 的值
- 默认值
  - `${VAR:-default}` -> 如果 `VAR` 已设置且非空,则为 `VAR` 的值,否则为 `default`
  - `${VAR-default}` -> 如果 `VAR` 已设置,则为 `VAR` 的值,否则为 `default`
- 必需值
  - `${VAR:?error}` -> 如果 `VAR` 已设置且非空,则为 `VAR` 的值,否则退出并显示错误
  - `${VAR?error}` -> 如果 `VAR` 已设置,则为 `VAR` 的值,否则退出并显示错误
- 替代值
  - `${VAR:+replacement}` -> 如果 `VAR` 已设置且非空,则为 `replacement`,否则为空
  - `${VAR+replacement}` -> 如果 `VAR` 已设置,则为 `replacement`,否则为空

插值也可以嵌套:

- `${VARIABLE:-${FOO}}`
- `${VARIABLE?$FOO}`
- `${VARIABLE:-${FOO:-default}}`

Compose 不支持其他扩展的 shell 样式功能,例如 `${VARIABLE/foo/bar}`。

Compose 处理 `$` 符号后面的任何字符串,只要它构成有效的变量定义 - 要么是字母数字名称(`[_a-zA-Z][_a-zA-Z0-9]*`),要么是以 `${` 开头的大括号字符串。在其他情况下,它将被保留而不尝试插值值。

当您的配置需要文字美元符号时,可以使用 `$$`(双美元符号)。这也可以防止 Compose 插值值,因此 `$$` 允许您引用不希望由 Compose 处理的环境变量。

```yml
web:
  build: .
  command: "$$VAR_NOT_INTERPOLATED_BY_COMPOSE"
```

如果 Compose 无法解析替换的变量且未定义默认值,它会显示警告并将变量替换为空字符串。

由于 Compose 文件中的任何值都可以通过变量替换进行插值,包括复杂元素的紧凑字符串表示法,因此插值在逐个文件的基础上应用于合并之前。

插值仅适用于 YAML 值,不适用于键。对于键实际上是任意用户定义字符串的少数地方,例如 [labels](/reference/compose-file/container-spec#labels) 或 [environment](/reference/compose-file/container-spec#environment),必须使用替代的等号语法才能应用插值。例如:

```yml
services:
  foo:
    labels:
      "$VAR_NOT_INTERPOLATED_BY_COMPOSE": "BAR"
```

```yml
services:
  foo:
    labels:
      - "$VAR_INTERPOLATED_BY_COMPOSE=BAR"
```
