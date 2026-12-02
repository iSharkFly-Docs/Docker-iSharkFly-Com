---
title: docker model skills
description: 为 AI 编码助手安装 Docker Model Runner 技能
---

# docker model skills

**描述：** 为 AI 编码助手安装 Docker Model Runner 技能

**用法：** `docker model skills`

## 描述

为 AI 编码助手安装 Docker Model Runner 技能。

技能是帮助 AI 编码助手理解如何有效使用 Docker Model Runner 进行本地模型推理的配置文件。

支持的目标：
  --codex     安装到 ~/.codex/skills（OpenAI Codex CLI）
  --claude    安装到 ~/.claude/skills（Claude Code）
  --opencode  安装到 ~/.config/opencode/skills（OpenCode）
  --dest      安装到自定义目录

示例：
  docker model skills --claude
  docker model skills --codex --claude
  docker model skills --dest /path/to/skills

## 选项

| 选项 | 默认值 | 描述 |
|--------|---------|-------------|
| `--claude` |  | 为 Claude Code 安装技能（~/.claude/skills） |
| `--codex` |  | 为 OpenAI Codex CLI 安装技能（~/.codex/skills） |
| `--dest` |  | 安装技能到自定义目录 |
| `-f`, `--force` |  | 覆盖现有技能而不提示 |
| `--opencode` |  | 为 OpenCode 安装技能（~/.config/opencode/skills） |
