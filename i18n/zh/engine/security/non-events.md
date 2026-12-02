---
title: Docker 安全非事件
description: Docker 缓解的安全漏洞回顾
---

# Docker 安全非事件

本页列出了 Docker 缓解的安全漏洞，这样在 Docker 容器中运行的进程从未受到该错误的影响——即使在它被修复之前。这假设容器在运行时没有添加额外的功能或未以 `--privileged` 运行。

下面的列表甚至远非完整。相反，它只是我们实际注意到已引起安全审查和公开披露漏洞的少数错误的样本。很可能，未被报告的错误数量远远超过已报告的错误数量。幸运的是，由于 Docker 通过 apparmor、seccomp 和删除功能默认安全的方法，它可能会像缓解已知错误一样缓解未知错误。

已缓解的错误：

* [CVE-2013-1956](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2013-1956)、
[1957](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2013-1957)、
[1958](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2013-1958)、
[1959](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2013-1959)、
[1979](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2013-1979)、
[CVE-2014-4014](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2014-4014)、
[5206](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2014-5206)、
[5207](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2014-5207)、
[7970](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2014-7970)、
[7975](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2014-7975)、
[CVE-2015-2925](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2015-2925)、
[8543](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2015-8543)、
[CVE-2016-3134](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2016-3134)、
[3135](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2016-3135) 等：
无特权用户命名空间的引入通过赋予此类用户对以前仅限 root 的系统调用（如 `mount()`）的合法访问权限，大大增加了无特权用户可用的攻击面。所有这些 CVE 都是由于引入用户命名空间而导致的安全漏洞的示例。Docker 可以使用用户命名空间来设置容器，但随后通过默认的 seccomp 配置文件禁止容器内的进程创建自己的嵌套命名空间，从而使这些漏洞无法利用。
* [CVE-2014-0181](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2014-0181)、
[CVE-2015-3339](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2015-3339)：
这些错误需要存在 setuid 二进制文件。Docker 通过 `NO_NEW_PRIVS` 进程标志和其他机制在容器内禁用 setuid 二进制文件。
* [CVE-2014-4699](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2014-4699)：
`ptrace()` 中的错误可能允许权限提升。Docker 使用 apparmor、seccomp 以及删除 `CAP_PTRACE` 在容器内禁用 `ptrace()`。三层保护！
* [CVE-2014-9529](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2014-9529)：
一系列精心制作的 `keyctl()` 调用可能导致内核 DoS / 内存损坏。Docker 使用 seccomp 在容器内禁用 `keyctl()`。
* [CVE-2015-3214](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2015-3214)、
[4036](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2015-4036)：这些是常见虚拟化驱动程序中的错误，可能允许访客操作系统用户在主机操作系统上执行代码。利用它们需要访问访客中的虚拟化设备。在不使用 `--privileged` 运行时，Docker 隐藏对这些设备的直接访问。有趣的是，这些似乎是容器"比虚拟机更安全"的情况，这与虚拟机"比容器更安全"的常见观点相反。
* [CVE-2016-0728](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2016-0728)：
由精心制作的 `keyctl()` 调用引起的释放后使用可能导致权限提升。Docker 使用默认的 seccomp 配置文件在容器内禁用 `keyctl()`。
* [CVE-2016-2383](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2016-2383)：
eBPF 中的错误——用于表达诸如 seccomp 过滤器之类的内核内 DSL——允许任意读取内核内存。`bpf()` 系统调用使用（讽刺的是）seccomp 在 Docker 容器内被阻止。
* [CVE-2016-3134](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2016-3134)、
[4997](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2016-4997)、
[4998](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2016-4998)：
使用 `IPT_SO_SET_REPLACE`、`ARPT_SO_SET_REPLACE` 和 `ARPT_SO_SET_REPLACE` 的 setsockopt 中的错误会导致内存损坏 / 本地权限提升。这些参数被 `CAP_NET_ADMIN` 阻止，Docker 默认情况下不允许使用。


未缓解的错误：

* [CVE-2015-3290](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2015-3290)、
[5157](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2015-5157)：内核的不可屏蔽中断处理中的错误允许权限提升。可以在 Docker 容器中利用，因为 `modify_ldt()` 系统调用目前没有使用 seccomp 阻止。
* [CVE-2016-5195](https://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2016-5195)：
在 Linux 内核的内存子系统处理私有只读内存映射的写时复制（COW）破坏的方式中发现了竞态条件，这允许无特权的本地用户获得对只读内存的写访问权限。也称为"脏牛"。
*部分缓解措施：*在某些操作系统上，此漏洞通过 `ptrace` 的 seccomp 过滤以及 `/proc/self/mem` 是只读的事实的组合得到缓解。
