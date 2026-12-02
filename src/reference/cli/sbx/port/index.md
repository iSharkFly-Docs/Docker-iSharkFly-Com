---
title: sbx port
description: Manage sandbox port publishing
---

# sbx port

**Description:** Manage sandbox port publishing

**Usage:** `sbx port COMMAND`

## Description

Manage sandbox port publishing.

List, publish, or unpublish the ports of a sandbox.

## Commands

| Command | Description |
|---------|-------------|
| [`sbx port ls`](/reference/cli/sbx/port/ls) | List published ports |
| [`sbx port publish`](/reference/cli/sbx/port/publish) | Publish ports |
| [`sbx port unpublish`](/reference/cli/sbx/port/unpublish) | Unpublish ports |

## Global options

| Option | Default | Description |
|--------|---------|-------------|
| `--cloud` |  | Dispatch to Docker Cloud Sandboxes API instead of local sandboxd (supported by a growing set of verbs — run 'sbx --cloud --help' for the current list) |
| `-D`, `--debug` |  | Enable debug logging |
| `--no-input` |  | Never prompt; commands that need an answer fail with the command to run instead |
