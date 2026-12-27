---
untranslated: true
title: API support for local and Cloud sandboxes
description: See which Sandboxes API features work on Cloud or with the local daemon.
---

# API support for local and Cloud sandboxes

The Local column assumes the experimental runtime is enabled.
See [local setup](/sandboxes-api/connect#local) or [Cloud authentication](/sandboxes-api/authentication)
to connect to the API.

## Feature matrix

| Feature | Local | Cloud |
| --- | :---: | :---: |
| [Sandbox lifecycle](/sandboxes-api/sdk/lifecycle) | Yes | Yes |
| What happens when you [stop a sandbox](/sandboxes-api/sdk/lifecycle#stop-restart-or-delete) | Processes end. Files persist. | Processes, memory, and files persist. |
| [Process and file requests](/sandboxes-api/sdk/lifecycle#check-a-stopped-sandbox) start a stopped sandbox | Yes | Only with auto-resume enabled |
| [Kits, environment, and compute](/sandboxes-api/sdk/environments) | Yes | Yes |
| [Commands, output, and terminals](/sandboxes-api/sdk/processes) | Yes | Yes |
| [Track operations](/sandboxes-api/sdk/operations) or [stream events over HTTP](https://docs.docker.com/reference/api/sandboxes/latest/operations/getOperationEvents/) | Yes | Yes |
| [TCP port publishing](/sandboxes-api/sdk/connectivity#publish-a-tcp-port) | Yes | Yes |
| [Managed volumes](/sandboxes-api/sdk/volumes) | [Check support](#check-your-target) | Yes |
| [Create and read stored secrets](/sandboxes-api/sdk/secrets) | Yes | Yes |
| [Manage approved domains](/sandboxes-api/sdk/secrets#approve-the-domains-a-secret-can-reach) | [Check support](#check-your-target) | [Check support](#check-your-target) |
| [Rotate a stored secret](/sandboxes-api/sdk/secrets#rotate-or-remove-the-credential) | No | Yes |
| [Mount a local directory](/sandboxes-api/sdk/volumes#mount-a-local-directory) | Yes | No |
| Sandbox updates and deadlines | No | Yes |
| [Transfer files](https://docs.docker.com/reference/api/sandboxes/latest/operations/getSandboxFileContent/) or [archives](https://docs.docker.com/reference/api/sandboxes/latest/operations/importSandboxFiles/) | [Use `sbx` nightly](/sandboxes-api/connect#local) | Yes |
| [Capture](https://docs.docker.com/reference/api/sandboxes/latest/operations/createSnapshot/) or [restore snapshots](https://docs.docker.com/reference/api/sandboxes/latest/operations/restoreSnapshot/) and [manage images](https://docs.docker.com/reference/api/sandboxes/latest/operations/listImages/) | No | Yes |
| Issue [endpoint tokens](https://docs.docker.com/reference/api/sandboxes/latest/operations/createEndpointToken/) or [SSH certificates](https://docs.docker.com/reference/api/sandboxes/latest/operations/createSshCertificate/) | No | Yes |
| [Schedule work](https://docs.docker.com/reference/api/sandboxes/latest/operations/listSchedules/) | No | [Check support](#check-your-target) |
| [Exchange an identity token](https://docs.docker.com/reference/api/sandboxes/latest/operations/exchangeIdentity/) | No | [Check support](#check-your-target) |
| Create a sandbox-owned inline secret | No | Token only |
{aria-label="Sandboxes API feature availability on the local daemon and in Cloud"}

## Check your target

Your `sbx` version and daemon settings determine what the local API serves.
In Cloud, support depends on the deployed API. The SDK version determines
which methods and options your code can use.

Send [`GET /v0/features`](https://docs.docker.com/reference/api/sandboxes/latest/operations/getFeatures/)
to your local daemon or the Cloud API, or [check deployment features](/sandboxes-api/sdk/operations#check-what-your-deployment-serves)
with the SDK. In the response's `actions` map, `served: true` means the target exposes
that action. Cloud checks your account permissions when you call the action.

- To create and attach a managed volume locally, look for `volume.create`
  with `served: true` and `bindings.volumes` in the `sandbox.create` inputs.
- To mount a local directory, look for `storage.host_path` in the
  `sandbox.create` inputs.
- For individual files, check `file.get_content` and `file.replace_content`.
  For archives, check `file.import` and `file.export`.
- To create a Cloud schedule, check `schedule.create`. To list schedules,
  check `schedule.list`.
- To exchange a Docker identity token in Cloud, check `identity.exchange`.
- To manage approved domains, check `secretapproveddomain.get` and
  `secretapproveddomain.replace`.
- To delete a stored secret locally, check `secret.delete`. For supported
  secret types, look for `secret_types` on `secret.create` for stored secrets
  or on `sandbox.create` for inline secrets.
