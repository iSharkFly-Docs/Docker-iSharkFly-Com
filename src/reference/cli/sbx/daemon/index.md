---
title: sbx daemon
description: Manage sandboxd daemon
---

# sbx daemon

**Description:** Manage sandboxd daemon

**Usage:** `sbx daemon COMMAND`

## Commands

| Command | Description |
|---------|-------------|
| [`sbx daemon log-level`](/reference/cli/sbx/daemon/log-level/) | Show or change sandboxd's per-category log levels |
| [`sbx daemon logs`](/reference/cli/sbx/daemon/logs) | Show the sandboxd daemon log |
| [`sbx daemon restart`](/reference/cli/sbx/daemon/restart) | Restart the sandboxd daemon |
| [`sbx daemon start`](/reference/cli/sbx/daemon/start) | Start the sandboxd daemon |
| [`sbx daemon status`](/reference/cli/sbx/daemon/status) | Show sandboxd daemon status |
| [`sbx daemon stop`](/reference/cli/sbx/daemon/stop) | Stop the sandboxd daemon |

## Global options

| Option | Default | Description |
|--------|---------|-------------|
| `--cloud` |  | Dispatch to Docker Cloud Sandboxes API instead of local sandboxd (supported by a growing set of verbs — run 'sbx --cloud --help' for the current list) |
| `-D`, `--debug` |  | Enable debug logging |
| `--no-input` |  | Never prompt; commands that need an answer fail with the command to run instead |
