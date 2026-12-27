---
untranslated: true
title: Docker Sandboxes FAQ
description: Answers about commercial use, Docker accounts, cloud plans, and
  organization governance for Docker Sandboxes.
---

# Docker Sandboxes FAQ

The CLI and local sandbox compute are free to use for commercial work.
Cloud compute charges depend on [your plan](/subscription-billing/plans/docker-sandboxes)
and the sandbox size you choose. For inference, you can use your own provider
or pay for [Docker AI Models](/sandboxes/models) from your prepaid balance.





Your Docker account authenticates the CLI when it pulls kits and images from
Docker. In the cloud, your account identifies the sandboxes you can open
and the resources you can use. For local sandboxes managed by an organization,
sign-in also identifies which governance policies apply to you.





Yes. Sign in with the same individual Docker account in both places. You
can open a cloud sandbox in the web console even if you created it with the
CLI. Your inference balance is also shared across local and cloud sandboxes.
See [Local and cloud sandboxes](/sandboxes/local-and-cloud) for what you can run in
each environment.





You can resume pay-as-you-go sandboxes on sbx flex at the same rates.

If you cancel sbx +, you can use your included sandbox until the end of
the billing period. To resume it after the downgrade, you need to
resubscribe to sbx + before the
[snapshot expires](/sandboxes-web/faq#how-long-is-a-paused-sandbox-snapshot-kept).
If you no longer need the sandbox, you can delete it on sbx flex.





Cloud sandboxes belong to individual accounts. Each person manages their
own sandboxes, secrets, MCP connections, and network policies. To give
teammates the same tools and configuration in their own sandboxes, you can
share a [kit](/sandboxes/kits/).





With an organization governance subscription, administrators can manage
network, filesystem, and MCP policies for licensed members' local sandboxes.
See [Organization governance](/ai-governance/organization/)
for sign-in enforcement, policy configuration, and auditing. Cloud sandboxes
have [separate network policies](/sandboxes/network-access).
