---
title: sbx template
description: Manage sandbox templates
---

# sbx template

**Description:** Manage sandbox templates

**Usage:** `sbx template COMMAND`

## Description

Manage sandbox templates.

Templates are saved snapshots of sandboxes that can be reused to create new
sandboxes with: sbx run --pull never -t TAG AGENT [WORKSPACE]

With --cloud:
Manage cloud sandbox templates.

Reuse a saved template with: sbx --cloud run --template TEMPLATE

Cloud snapshots and loads typically produce multi-GB artifacts and take
several minutes. See https://docs.docker.com/ai/sandboxes/ for details.

## Commands

| Command | Description |
|---------|-------------|
| [`sbx template inspect`](/reference/cli/sbx/template/inspect) | Show template details |
| [`sbx template load`](/reference/cli/sbx/template/load) | Load an image from a tar file into the sandbox runtime |
| [`sbx template ls`](/reference/cli/sbx/template/ls) | List template images |
| [`sbx template prune`](/reference/cli/sbx/template/prune) | Remove unused template images |
| [`sbx template rm`](/reference/cli/sbx/template/rm) | Remove a template image |
| [`sbx template save`](/reference/cli/sbx/template/save) | Save a snapshot of the sandbox as a template |

## Global options

| Option | Default | Description |
|--------|---------|-------------|
| `--cloud` |  | Dispatch to Docker Cloud Sandboxes API instead of local sandboxd (supported by a growing set of verbs — run 'sbx --cloud --help' for the current list) |
| `-D`, `--debug` |  | Enable debug logging |
| `--no-input` |  | Never prompt; commands that need an answer fail with the command to run instead |
