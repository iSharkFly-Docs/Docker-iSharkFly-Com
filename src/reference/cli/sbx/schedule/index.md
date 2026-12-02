---
title: sbx schedule
description: Manage scheduled cloud sandbox runs (cloud-only)
---

# sbx schedule

**Description:** Manage scheduled cloud sandbox runs (cloud-only)

**Usage:** `sbx schedule COMMAND`

## Description

Manage schedules that start cloud sandboxes on a cron cadence.

Schedules are a cloud-only feature; every subcommand requires --cloud.

## Commands

| Command | Description |
|---------|-------------|
| [`sbx schedule create`](/reference/cli/sbx/schedule/create) | Create a schedule that runs a kit on a cron cadence |
| [`sbx schedule inspect`](/reference/cli/sbx/schedule/inspect) | Show schedule details |
| [`sbx schedule ls`](/reference/cli/sbx/schedule/ls) | List schedules |
| [`sbx schedule rm`](/reference/cli/sbx/schedule/rm) | Remove a schedule |
| [`sbx schedule run`](/reference/cli/sbx/schedule/run) | Start a run of a schedule now |
| [`sbx schedule runs`](/reference/cli/sbx/schedule/runs/) | List the runs of a schedule |
| [`sbx schedule update`](/reference/cli/sbx/schedule/update) | Update a schedule's settings or what it runs |

## Global options

| Option | Default | Description |
|--------|---------|-------------|
| `--cloud` |  | Dispatch to Docker Cloud Sandboxes API instead of local sandboxd (supported by a growing set of verbs — run 'sbx --cloud --help' for the current list) |
| `-D`, `--debug` |  | Enable debug logging |
| `--no-input` |  | Never prompt; commands that need an answer fail with the command to run instead |
