---
untranslated: true
title: Sandbox lifecycle
description: Understand what happens to an agent, its processes, and your files
  when you leave, stop, resume, or remove a Docker Sandbox.
---

# Sandbox lifecycle

Closing a terminal ends your connection to the sandbox. The agent can keep
working as long as the sandbox stays running. If you stop the sandbox, your
files and installed tools are still there when you return.

## Sandbox lifetimes

A local sandbox has no expiration timer. It normally stops after its last
session ends. You can
[keep it running in the background](/sandboxes-cli/usage#keep-a-sandbox-running-in-the-background)
to leave a service available between sessions.

Disconnecting from a cloud sandbox leaves it running. At creation, you can
choose a time limit (TTL) and what happens when the time runs out: the
sandbox can stop, restart, or be removed. You can also run a cloud sandbox
without a deadline. For example, an agent that listens for incoming work
can stay available while your computer is offline.

Pay-as-you-go compute is billed for the time the sandbox runs, including
time spent waiting for work. Billing pauses while the sandbox is stopped.
The [sandbox included with sbx +](/sandboxes/local-and-cloud#choose-cloud-compute)
has no additional compute charge. Choose a lifetime in the
[web console](/sandboxes-web/sandboxes#choose-a-lifetime)
or [with the CLI](/sandboxes-cli/cloud/lifetimes).

## Stop and return later

When you return to a stopped local sandbox, start the sandbox and rerun any
commands you still need.

Processes in a cloud sandbox pause when you stop the sandbox and continue
when you resume it.

Use the CLI to manage a [local sandbox](/sandboxes-cli/usage#start-stop-and-remove)
or a [cloud sandbox](/sandboxes-cli/cloud/usage#stop-or-remove-a-sandbox).
You can also manage cloud sandboxes [in the web console](/sandboxes-web/sandboxes#manage-the-lifecycle).

## Maintenance restarts

A cloud sandbox can pause for maintenance and resume on another host without
advance notice. The sandbox keeps its ID, name, files, and deadline. Running
processes usually resume from memory, but the clock inside the sandbox jumps
forward by the length of the pause.

Open network connections close, and published endpoints are unavailable
during the restart. For a long-running agent, configure clients to reconnect
and save progress so the agent can start again if necessary.

## Keep your files

Removing a sandbox deletes its filesystem. Where you [keep your project
files](/sandboxes/workspaces) determines which changes survive removal. If your cloud sandbox is
[configured for deletion on timeout](/sandboxes-cli/cloud/lifetimes#set-a-deadline),
save any work you need before it expires. A host failure can also cause a
cloud sandbox to lose its memory and filesystem. Push commits or copy
important results to external storage as the agent works.

| Where the agent worked | How to retain your work |
| --- | --- |
| In a directory mounted from your computer | You'll find the edits in the same directory on your computer. |
| In a private checkout created with local clone mode | Commit your changes and [fetch the branch on your computer](/sandboxes-cli/workflows/git) or push it to a remote. |
| In the sandbox's own filesystem | Copy files from the [local](/sandboxes-cli/usage#copy-files-between-host-and-sandbox) or [cloud sandbox](/sandboxes-cli/cloud/usage#transfer-files), or push commits to a Git remote. |
| On a persistent volume | Keep the volume to reuse its contents. Check which [local kit volumes survive removal](/sandboxes-cli/use-kits#keep-kit-data-when-recreating-a-sandbox). An experimental [cloud volume](/sandboxes-cli/cloud/usage#use-persistent-volumes) saves a snapshot when its sandbox exits. |

## Scheduled runs

A schedule runs a prompt or command at the interval you choose. Each run
starts a fresh cloud sandbox from the saved kit and settings. When the task
finishes or reaches its time limit, the sandbox and its files are deleted.

Have the agent save results outside the sandbox before the run ends. For
example, a scheduled review can post its findings to a GitHub issue.

Create a schedule with the [CLI](/sandboxes-cli/cloud/schedules)
or in the [web console](/sandboxes-web/schedules).

## Triggered runs

A [webhook trigger](/sandboxes-web/triggers) runs a prompt or
command when another service sends an event. The first run starts a fresh
cloud sandbox. Related runs share that sandbox.

The sandbox stops when no work is queued and resumes with its files intact
for the next related run. The sandbox and its files are deleted when the
sender signals that the work is complete or when the
[maximum lifetime for related runs](/sandboxes-web/triggers#how-long-files-are-available)
expires.
