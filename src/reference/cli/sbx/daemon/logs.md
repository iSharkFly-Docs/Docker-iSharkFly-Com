---
title: sbx daemon logs
description: Show the sandboxd daemon log
---

# sbx daemon logs

**Description:** Show the sandboxd daemon log

**Usage:** `sbx daemon logs [flags]`

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `--follow` |  | Keep printing new lines until interrupted |
| `-n`, `--tail` | `100` | Number of recent lines to show |

## Global options

| Option | Default | Description |
|--------|---------|-------------|
| `--cloud` |  | Dispatch to Docker Cloud Sandboxes API instead of local sandboxd (supported by a growing set of verbs — run 'sbx --cloud --help' for the current list) |
| `-D`, `--debug` |  | Enable debug logging |
| `--no-input` |  | Never prompt; commands that need an answer fail with the command to run instead |

## Examples

```console
sbx daemon logs

# Keep printing new lines
sbx daemon logs --follow
```
