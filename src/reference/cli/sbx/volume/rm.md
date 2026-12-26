---
title: sbx volume rm
description: Remove persistent volumes
---

# sbx volume rm

**Description:** Remove persistent volumes

**Usage:** `sbx volume rm NAME [NAME...] [flags]`

## Description

Remove persistent volumes by name.

Without --cloud, NAME is a retained local Kit volume as "sbx volume ls"
lists it. Remove its sandbox first, including a stopped one. The data is
deleted and cannot be recovered.

With --cloud, NAME is one cloud volume. Detach the volume before removing
it.

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `-f`, `--force` |  | Skip confirmation prompt |
| `--format` |  | Output format: table, json or yaml |
| `--json` |  | Output in JSON format |

## Global options

| Option | Default | Description |
|--------|---------|-------------|
| `--cloud` |  | Dispatch to Docker Cloud Sandboxes API instead of local sandboxd (supported by a growing set of verbs — run 'sbx --cloud --help' for the current list) |
| `-D`, `--debug` |  | Enable debug logging |
| `--no-input` |  | Never prompt; commands that need an answer fail with the command to run instead |

## Examples

```console
sbx volume rm sandbox-volume-0123abcd

# Remove every volume retained for a sandbox
sbx volume rm $(sbx volume ls -q --sandbox my-sandbox)

sbx --cloud volume rm my-cache
```
