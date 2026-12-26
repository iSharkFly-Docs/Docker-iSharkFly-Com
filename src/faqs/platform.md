---
title: Platform FAQs
description: Frequently asked questions about Docker platform security,
  containers, networking, and VMs.
outline:
  - 2
  - 2
---

# Platform FAQs

## General



If you've discovered a security vulnerability in Docker, report it responsibly to security@docker.com so Docker can quickly address it.





Docker Hub locks out users after 10 failed sign-in attempts within 5 minutes. The lockout lasts 5 minutes. It applies to Docker Hub, Docker Desktop, and Docker Scout sign-ins.





Passwords must be 9 to 128 characters long and can't be the same as your username. Docker doesn't require specific character types or restrict reusing a previous password, but as a security best practice, don't reuse passwords. For details, see [Password requirements](/accounts/individual/create-account#password-requirements).





No. Your identity provider controls the password policy for SSO sign-ins.





You can configure physical multi-factor authentication (MFA) through SSO using your identity provider (IdP). Check with your IdP if they support physical MFA devices like YubiKeys.





Docker uses tokens to manage user sessions with different expiration periods:

- Docker Desktop: Signs you out after 90 days, or 30 days of inactivity
- Docker Hub and Docker Home: Sign you out after 24 hours

Docker also supports your IdP's default session timeout through SAML attributes. For more information, see [SSO attributes](/security/authentication/single-sign-on/connect#sso-attributes).





Organizations use verified domains to distinguish user types. Team members with email domains other than verified domains appear as "Guest" users in the organization.





Docker activity logs are available for 90 days. You're responsible for exporting logs or setting up drivers to send logs to your internal systems for longer retention.





Yes, use the [Export Members](/accounts/organization/manage/members#export-members-csv-file) feature to export a CSV file containing your organization's users with role and team information.





If SCIM isn't turned on, you must manually remove users from the organization. SCIM can automate user removal, but only for users added after SCIM is turned on. Users added before SCIM was turned on must be removed manually.

For more information, see [Manage organization members](/accounts/organization/manage/members).





For information about metadata stored by Docker Scout, see [Data handling](/scout/deep-dive/data-handling).





Security vetting for extensions isn't implemented. Extensions aren't covered as part of Docker's Third-Party Risk Management Program.





No direct setting exists to disable private repositories. However, [Registry Access Management](/desktop/enterprise/hardened-desktop/registry-access-management) lets administrators control which registries developers can access through Docker Desktop via Docker Home.



## Docker Desktop



Docker Desktop uses the host operating system's secure key management to store authentication tokens:

- macOS: [Keychain](https://support.apple.com/guide/security/keychain-data-protection-secb0694df1a/web)
- Windows: [Security and Identity API via Wincred](https://learn.microsoft.com/en-us/windows/win32/api/wincred/)
- Linux: [Pass](https://www.passwordstore.org/).



### Containers



Docker Desktop runs all containers inside a customized Linux virtual machine (except for native Windows containers). This adds strong isolation between containers and the host machine, even when containers run as root.

Important considerations include:

- Containers have access to host files configured for file sharing via Docker Desktop settings
- Containers run as root with limited capabilities inside the Docker Desktop VM by default
- Privileged containers (`--privileged`, `--pid=host`, `--cap-add`) run with elevated privileges inside the VM, giving them access to VM internals and Docker Engine

With Enhanced Container Isolation turned on, each container runs in a dedicated Linux user namespace inside the Docker Desktop VM. Even privileged containers only have privileges within their container boundary, not the VM. ECI uses advanced techniques to prevent containers from breaching the Docker Desktop VM and Docker Engine.





Containers can only access host files that are:

1. Shared using Docker Desktop settings
1. Explicitly bind-mounted into the container (e.g., `docker run -v /path/to/host/file:/mnt`)





No. Host file sharing uses a user-space file server (running in `com.docker.backend` as the Docker Desktop user), so containers can only access files that the Docker Desktop user already has permission to access.



### Networking and VMs



Docker Desktop doesn't have a built-in mechanism for this, but you can use process-level firewalls on the host. Apply rules to the `com.docker.vpnkit` user-space process to control where it can connect (DNS allowlists, packet filters) and which ports/protocols it can use.

For enterprise environments, consider [Air-gapped containers](/desktop/enterprise/hardened-desktop/air-gapped-containers) which provide network access controls for containers.





Yes. Docker Desktop uses a user-space process (`com.docker.vpnkit`) for network connectivity, which inherits constraints like firewall rules, VPN settings, and HTTP proxy properties from the user that launched it.





No. The `DockerDesktopVM` name is hard-coded in the service, so you cannot use Docker Desktop to create or manipulate other virtual machines.





Docker Desktop uses the same VM processes for both WSL 2 (in the `docker-desktop` distribution) and Hyper-V (in `DockerDesktopVM`). Host/VM communication uses `AF_VSOCK` hypervisor sockets (shared memory) rather than network switches or interfaces. All host networking is performed using standard TCP/IP sockets from the `com.docker.vpnkit.exe` and `com.docker.backend.exe` processes.

For more information, see [How Docker Desktop networking works under the hood](https://www.docker.com/blog/how-docker-desktop-networking-works-under-the-hood/).
