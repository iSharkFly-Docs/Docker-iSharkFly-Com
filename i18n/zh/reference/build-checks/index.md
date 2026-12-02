---
title: 构建检查
description: |-
  BuildKit 内置支持基于一组预定义规则来分析您的构建配置,
  以强制执行 Dockerfile 和构建最佳实践。
---

# 构建检查

BuildKit 内置支持基于一组预定义规则来分析您的构建配置,以强制执行 Dockerfile 和构建最佳实践。
遵循这些规则有助于避免错误并确保您的 Dockerfile 具有良好的可读性。

检查作为构建调用运行,但不是生成构建输出,而是执行一系列检查来验证您的构建是否违反任何规则。要运行检查,请使用 `--check` 标志:

```console
$ docker build --check .
```

要了解有关如何使用构建检查的更多信息,请参阅
[检查您的构建配置](/build/checks)。

<table>
  <thead>
    <tr>
      <th>名称</th>
      <th>描述</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="/reference/build-checks/stage-name-casing">StageNameCasing</a></td>
      <td>阶段名称应使用小写</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/from-as-casing">FromAsCasing</a></td>
      <td>'as' 关键字应与 'from' 关键字的大小写匹配</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/no-empty-continuation">NoEmptyContinuation</a></td>
      <td>空的续行将在未来版本中变成错误</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/consistent-instruction-casing">ConsistentInstructionCasing</a></td>
      <td>Dockerfile 中的所有命令应使用相同的大小写(全部大写或全部小写)</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/duplicate-stage-name">DuplicateStageName</a></td>
      <td>阶段名称应该是唯一的</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/reserved-stage-name">ReservedStageName</a></td>
      <td>保留字不应用作阶段名称</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/json-args-recommended">JSONArgsRecommended</a></td>
      <td>建议为 ENTRYPOINT/CMD 使用 JSON 参数,以防止与操作系统信号相关的意外行为</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/maintainer-deprecated">MaintainerDeprecated</a></td>
      <td>MAINTAINER 指令已弃用,请改用标签来定义镜像作者</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/undefined-arg-in-from">UndefinedArgInFrom</a></td>
      <td>FROM 命令必须使用已声明的 ARG</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/workdir-relative-path">WorkdirRelativePath</a></td>
      <td>如果基础镜像发生变化,没有在构建中声明绝对工作目录的相对工作目录可能会产生意外结果</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/undefined-var">UndefinedVar</a></td>
      <td>变量应在使用前定义</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/multiple-instructions-disallowed">MultipleInstructionsDisallowed</a></td>
      <td>同一阶段中不应使用多个相同类型的指令</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/legacy-key-value-format">LegacyKeyValueFormat</a></td>
      <td>不应使用带有空格分隔符的旧版键/值格式</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/redundant-target-platform">RedundantTargetPlatform</a></td>
      <td>在 FROM 中将平台设置为预定义的 $TARGETPLATFORM 是多余的,因为这是默认行为</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/secrets-used-in-arg-or-env">SecretsUsedInArgOrEnv</a></td>
      <td>敏感数据不应在 ARG 或 ENV 命令中使用</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/invalid-default-arg-in-from">InvalidDefaultArgInFrom</a></td>
      <td>全局 ARG 的默认值导致空的或无效的基础镜像名称</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/from-platform-flag-const-disallowed">FromPlatformFlagConstDisallowed</a></td>
      <td>FROM --platform 标志不应使用常量值</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/copy-ignored-file">CopyIgnoredFile</a></td>
      <td>尝试复制被 .dockerignore 排除的文件</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/invalid-definition-description">InvalidDefinitionDescription (实验性)</a></td>
      <td>构建阶段或参数的注释应遵循格式: `# &lt;arg/stage name> &lt;description>`。如果这不是描述注释,请在指令和注释之间添加空行或注释。</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/expose-proto-casing">ExposeProtoCasing</a></td>
      <td>EXPOSE 指令中的协议应使用小写</td>
    </tr>
    <tr>
      <td><a href="/reference/build-checks/expose-invalid-format">ExposeInvalidFormat</a></td>
      <td>EXPOSE 指令中不应使用 IP 地址和主机端口映射。这将在未来版本中变成错误</td>
    </tr>
  </tbody>
</table>
