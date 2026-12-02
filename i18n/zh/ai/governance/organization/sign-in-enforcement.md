---
title: Docker 沙盒的登录强制
description: 要求 Docker 沙盒用户以组织成员身份登录，通过端点管理强制执行。
---

# Docker 沙盒的登录强制

> **订阅：** AI 治理  
> **适用于：** 管理员

组织策略仅在开发者以组织成员身份登录 Docker 沙盒时适用。没有登录强制，开发者可以使用个人账户登录并绕过这些策略。登录强制在机器本身上弥补了这一差距，用户无法覆盖它。

要设置它，您需要编写一个列出您组织的强制配置，在一台机器上测试它，然后使用您的端点管理工具将其部署到开发者的机器上。

## 登录强制的工作原理

1. 管理员通过 MDM、组策略或配置管理将强制配置部署到托管端点，指定一个或多个允许的 Docker 组织 slug。
2. 当用户运行 `sbx login` 时，他们向 Docker 进行身份验证。凭据临时保存，然后 Docker 沙盒调用 Docker API 验证组织成员资格。
3. 如果用户属于至少一个允许的组织，登录成功并保留凭据。
4. 如果不属于，Docker 沙盒立即撤销保存的凭据，用户收到一条[拒绝消息](#check-what-denied-developers-see)，列出所需的组织。

无论组织成员资格如何，`sbx login` 和 `sbx logout` 始终运行。其他命令需要有效的登录会话，因此在拒绝登录后它们会失败，直到用户使用允许的账户登录。

## 编写强制配置

配置列出开发者必须属于的组织，以及可选的联系人。每个平台使用相同的字段。规范的 JSON 表示：

```json
{
  "allowedOrgs": ["docker", "acme-corp"],
  "adminEmail": "it-security@acme-corp.com",
  "adminURL": "https://acme-corp.atlassian.net/servicedesk/it",
  "adminName": "ACME IT Security Team"
}
```

| 字段         | 类型            | 必需 | 描述                                                                                         |
| ------------- | --------------- | -------- | --------------------------------------------------------------------------------------------------- |
| `allowedOrgs` | 字符串列表 | 是      | Docker 组织 slug。用户必须是其中至少一个的成员。匹配不区分大小写。 |
| `adminName`   | 字符串          | 否       | 拒绝消息中显示的管理员或团队显示名称。                                     |
| `adminEmail`  | 字符串          | 否       | 拒绝消息中显示的联系电子邮件。                                                          |
| `adminURL`    | 字符串          | 否       | 拒绝消息中显示的帮助台或访问请求 URL。                                        |

如果 `allowedOrgs` 为空或缺失，强制处于非活动状态，任何经过身份验证的用户都可以使用 Docker 沙盒。

可选的 `adminName`、`adminEmail` 和 `adminURL` 字段为被拒绝的用户提供解决路径。包括您的组织用于访问请求的联系方式。

## 在一台机器上测试配置

在部署到每台机器之前，在一台机器上编写配置并确认 `sbx login` 的行为符合您的预期。

<Tabs :tabs="[{label:'macOS',value:'macOS'},{label:'Windows',value:'Windows'},{label:'Linux',value:'Linux'}]">

<TabItem value="macOS">

将配置写入用户首选项域：

```console
$ defaults write com.docker.sbx allowedOrgs -array "acme-corp"
$ defaults write com.docker.sbx adminEmail "it@acme.com"
```

删除测试配置：

```console
$ defaults delete com.docker.sbx
```

`defaults write` 使用用户首选项域，而不是托管首选项域。在托管设备上，MDM 配置文件具有权威性，同一域中的用户级设置将被忽略。

</TabItem>

<TabItem value="Windows">

在提升的 PowerShell 会话中运行以下命令。使用 `New-ItemProperty` 以显式类型创建值。`Set-ItemProperty` 不创建新值。

```powershell
New-Item -Path "HKLM:\SOFTWARE\Policies\Docker\SBX" -Force

New-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Docker\SBX" `
  -Name "allowedOrgs" -Value @("acme-corp") -PropertyType MultiString -Force
New-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Docker\SBX" `
  -Name "adminEmail" -Value "it@acme.com" -PropertyType String -Force
```

删除测试配置：

```powershell
Remove-Item -Path "HKLM:\SOFTWARE\Policies\Docker\SBX" -Recurse -Force
```

</TabItem>

<TabItem value="Linux">

编写配置文件并设置其所有权：

```console
$ sudo mkdir -p /etc/docker-sbx
$ sudo tee /etc/docker-sbx/config.json <<'EOF'
{"allowedOrgs": ["acme-corp"], "adminEmail": "it@acme.com"}
EOF
$ sudo chown root:root /etc/docker-sbx/config.json
$ sudo chmod 644 /etc/docker-sbx/config.json
```

删除测试配置：

```console
$ sudo rm -f /etc/docker-sbx/config.json
```

</TabItem>

</Tabs>

然后使用属于允许组织的账户运行 `sbx login`，再使用不属于的账户运行。第二次登录被拒绝，显示[检查被拒绝开发者看到的内容](#check-what-denied-developers-see)中描述的消息。

## 将配置部署到您的托管机器

使用您现有的端点管理工具部署配置。每个平台从普通用户无法修改的原生位置读取配置。

<Tabs :tabs="[{label:'macOS',value:'macOS'},{label:'Windows',value:'Windows'},{label:'Linux',value:'Linux'}]">

<TabItem value="macOS">

在 macOS 上，配置是托管首选项域 `com.docker.sbx`。

通过任何 MDM 解决方案（如 Jamf 或 Intune）将其部署为自定义配置文件。MDM 部署的配置文件优先于用户级首选项，只能通过将设备从 MDM 管理中删除才能删除，因此用户无法覆盖它们。

以下 `.mobileconfig` 有效负载设置允许的组织和管理员联系方式：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
  "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>PayloadContent</key>
  <array>
    <dict>
      <key>PayloadType</key>
      <string>com.apple.ManagedClient.preferences</string>
      <key>PayloadVersion</key>
      <integer>1</integer>
      <key>PayloadIdentifier</key>
      <string>com.docker.sbx.policy</string>
      <key>PayloadUUID</key>
      <string><!-- generate a UUID --></string>
      <key>PayloadEnabled</key>
      <true/>
      <key>PayloadDisplayName</key>
      <string>Docker Sandboxes Policy</string>
      <key>PayloadContent</key>
      <dict>
        <key>com.docker.sbx</key>
        <dict>
          <key>Forced</key>
          <array>
            <dict>
              <key>mcx_preference_settings</key>
              <dict>
                <key>allowedOrgs</key>
                <array>
                  <string>acme-corp</string>
                </array>
                <key>adminEmail</key>
                <string>it-security@acme-corp.com</string>
                <key>adminURL</key>
                <string>https://acme-corp.atlassian.net/servicedesk/it</string>
                <key>adminName</key>
                <string>ACME IT Security</string>
              </dict>
            </dict>
          </array>
        </dict>
      </dict>
    </dict>
  </array>
</dict>
</plist>
```

</TabItem>

<TabItem value="Windows">

在 Windows 上，配置是 `HKLM\SOFTWARE\Policies\Docker\SBX` 下的一组注册表值。通过组策略、Intune 或任何可以写入注册表值的端点管理工具部署它们。

| 值名称    | 类型           | 描述                                         |
| ------------- | -------------- | --------------------------------------------------- |
| `allowedOrgs` | `REG_MULTI_SZ` | 多字符串列表，每个字符串一个组织 slug |
| `adminName`   | `REG_SZ`       | 管理员或团队名称（可选）               |
| `adminEmail`  | `REG_SZ`       | 联系电子邮件（可选）                            |
| `adminURL`    | `REG_SZ`       | 帮助台 URL（可选）                            |

</TabItem>

<TabItem value="Linux">

在 Linux 上，配置是 `/etc/docker-sbx/config.json` 处的 root 拥有的 JSON 文件。

通过 Ansible、Puppet、Chef 或 Salt 等配置管理工具部署它。文件必须由 root 拥有，权限为 `644`。

```json
{
  "allowedOrgs": ["acme-corp"],
  "adminEmail": "it-security@acme-corp.com",
  "adminURL": "https://acme-corp.atlassian.net/servicedesk/it",
  "adminName": "ACME IT Security"
}
```

如果文件是符号链接、不是常规文件、不由 root 拥有，或者组或其他人可写，Linux 加载程序会默认关闭。任何偏差都被视为配置错误，`sbx login` 被拒绝并显示描述性消息。使用[在一台机器上测试配置](#test-the-configuration-on-one-machine)中的命令部署可通过这些检查。

</TabItem>

</Tabs>

## 检查被拒绝开发者看到的内容 {#check-what-denied-developers-see}

当用户使用不是允许组织成员的账户登录时，他们会被注销并显示拒绝消息。仅显示您配置的联系字段。例如，如果只设置了 `adminEmail`，则省略 URL 行。

未配置管理员联系方式时：

```text
Access denied: Your administrator requires you to be logged into an account
that is a member of one of the following Docker organizations:
  - acme-corp

Sign in with an account that belongs to one of these organizations, or
contact your administrator for access.
```

配置了管理员联系方式时：

```text
Access denied: Your administrator requires you to be logged into an account
that is a member of one of the following Docker organizations:
  - acme-corp

For access, contact ACME IT Security:
  Email: it-security@acme-corp.com
  URL:   https://acme-corp.atlassian.net/servicedesk/it
```

## 关闭强制

要在机器上关闭登录强制，请使用与部署相同的工具删除配置。您也可以将 `allowedOrgs` 留空，这会使强制处于非活动状态，任何经过身份验证的用户都可以使用 Docker 沙盒。
