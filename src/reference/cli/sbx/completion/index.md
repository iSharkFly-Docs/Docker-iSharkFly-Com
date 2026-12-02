---
title: sbx completion
description: Generate the autocompletion script for the specified shell
---

# sbx completion

**Description:** Generate the autocompletion script for the specified shell

**Usage:** `sbx completion COMMAND`

## Description

Generate the autocompletion script for sbx for the specified shell.
See each sub-command's help for details on how to use the generated script.


## Commands

| Command | Description |
|---------|-------------|
| [`sbx completion bash`](/reference/cli/sbx/completion/bash) | Generate the autocompletion script for bash |
| [`sbx completion fish`](/reference/cli/sbx/completion/fish) | Generate the autocompletion script for fish |
| [`sbx completion powershell`](/reference/cli/sbx/completion/powershell) | Generate the autocompletion script for powershell |
| [`sbx completion zsh`](/reference/cli/sbx/completion/zsh) | Generate the autocompletion script for zsh |

## Global options

| Option | Default | Description |
|--------|---------|-------------|
| `--cloud` |  | Dispatch to Docker Cloud Sandboxes API instead of local sandboxd (supported by a growing set of verbs — run 'sbx --cloud --help' for the current list) |
| `-D`, `--debug` |  | Enable debug logging |
| `--no-input` |  | Never prompt; commands that need an answer fail with the command to run instead |
