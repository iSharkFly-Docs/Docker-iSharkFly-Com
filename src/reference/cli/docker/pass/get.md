---
title: docker pass get
description: Get a secret from a keystore.
---

# docker pass get

**Description:** Get a secret from a keystore.

**Usage:** `docker pass get NAME [flags]`

## Description

Retrieves a named secret from the local OS keychain and prints its ID. The
secret value is masked.

`--reveal` shows the secret value in plaintext.

## Options

| Option | Default | Description |
|--------|---------|-------------|
| `--reveal` |  | Show the secret value in plaintext |

## Examples

### Show a secret with its value masked:

```console
$ docker pass get POSTGRES_PASSWORD
```

### Show the secret value in plaintext:

```console
$ docker pass get --reveal POSTGRES_PASSWORD
```
