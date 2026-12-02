#!/usr/bin/env python3
"""
Translate Docker Desktop for Windows Edge release notes to Chinese.
Efficiently translates only user-facing text while preserving technical content.
"""

import re

def translate_line(line):
    """Translate a single line according to the rules."""

    # Skip empty lines
    if not line.strip():
        return line

    # Translate frontmatter
    if line.strip().startswith('title:'):
        return line.replace('Docker Desktop for Windows Edge Release notes',
                          'Docker Desktop for Windows Edge 版本说明')
    if line.strip().startswith('description:'):
        return line.replace('Change log / release notes per edge release',
                          '每个 edge 版本的更新日志/版本说明')

    # Translate main heading
    if line.strip() == '# Docker Desktop for Windows Edge Release notes':
        return '# Docker Desktop for Windows Edge 版本说明\n'

    # Translate common section headers
    if line.strip() == '### Upgrades':
        return '### 升级\n'
    if line.strip() == '### New':
        return '### 新功能\n'
    if line.strip() == '### Bug fixes and minor changes':
        return '### 错误修复和小改进\n'
    if line.strip() == '### Known issues':
        return '### 已知问题\n'
    if line.strip() == '### Deprecation' or line.strip() == '* Deprecation':
        return '### 弃用\n'
    if line.strip() == '### Experimental':
        return '### 实验性功能\n'
    if line.strip() == '### Security':
        return '### 安全\n'

    # Translate introductory paragraph
    if 'This page contains information about Docker Desktop Edge releases' in line:
        return '本页面包含有关 Docker Desktop Edge 版本的信息。Edge 版本让您可以提前访问我们的最新功能。请注意，某些功能可能是实验性的，其中一些可能永远不会到达稳定版本。\n'

    if 'For Docker Desktop system requirements, see' in line:
        return ' 有关 Docker Desktop 系统要求，请参阅\n'

    if 'This release contains a Kubernetes upgrade' in line:
        return '\n此版本包含 Kubernetes 升级。请注意，安装 Docker Desktop 后，您的本地 Kubernetes 集群将被重置。\n'

    # Translate descriptive bullet points (keep technical details)
    # Common patterns to translate
    translations = {
        'Fixed an issue': '修复了一个问题',
        'Fixed a bug': '修复了一个错误',
        'Fixed a rare': '修复了一个罕见',
        'Fixed': '修复了',
        'Addressed an issue': '解决了一个问题',
        'Resolved an issue': '解决了一个问题',
        'Improved': '改进了',
        'Added': '添加了',
        'Removed': '移除了',
        'Updated': '更新了',
        'Upgraded': '升级了',
        'Enhanced': '增强了',
        'Introduced': '引入了',
        'Deprecated': '弃用了',
        'Changed': '更改了',
        'Reverted': '恢复了',
        'Disabled': '禁用了',
        'Enabled': '启用了',
        'Increased': '增加了',
        'Decreased': '减少了',
        'Reduced': '减少了',
        'Optimized': '优化了',
        'Backported': '回植了',
        ' causing ': ' 导致 ',
        ' related to ': ' 相关的 ',
        ' that ': ' ',
        ' where ': ' 其中 ',
        ' when ': ' 当 ',
        ' with ': ' 使用 ',
        ' to fail': ' 失败',
        ' to start': ' 启动',
        ' to crash': ' 崩溃',
        ' an unexpected': ' 意外的',
        ' an error': ' 错误',
        ' the issue': ' 问题',
        ' the bug': ' 错误',
        'Use of three digit version number': '使用三位版本号',
        'updates will be much smaller': '更新将会小得多',
        'applied using delta patches': '使用增量补丁应用',
        'Starting with': '从',
        'Note that': '请注意',
        'your local Kubernetes cluster will be reset': '您的本地 Kubernetes 集群将被重置',
        'after installing Docker Desktop': '在安装 Docker Desktop 后',
        'cannot be installed on': '无法安装在',
        'anymore': '上了',
        'will now appear in': '现在将出现在',
        'If you have enabled': '如果您已启用',
        'the scan results': '扫描结果',
        'Vulnerability Scanning': '漏洞扫描',
        'File sharing': '文件共享',
        'Filesharing': '文件共享',
        'the user is now notified': '现在会通知用户',
        'and can decide': '并可以决定',
        'instead of always': '而不是总是',
        'avoid hanging when': '避免挂起当',
        'is in a broken state': '处于损坏状态时',
        'does not watch': '不监视',
        'the parent directory': '父目录',
        'Always flush': '始终刷新',
        'file system caches': '文件系统缓存',
        'synchronously on': '同步地在',
        'container start': '容器启动时',
        'under heavy load': '在重负载下',
        'can intermittently cause': '可能间歇性地导致',
        'to reduce the CPU usage': '以减少 CPU 使用率',
        'Downgraded the kernel to': '将内核降级到',
        'When sharing a file into a container': '当将文件共享到容器中时',
        ' in a loop': ' 循环中',
        'Fixes': '修复',
        'See': '参见',
        'fixes': '修复',
    }

    # Apply translations for bullet points
    if line.strip().startswith('-') or line.strip().startswith('*'):
        result = line
        for en, zh in translations.items():
            result = result.replace(en, zh)
        return result

    # Return unchanged if no translation needed
    return line

def main():
    source_file = '/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/desktop/previous-versions/edge-releases-windows.md'
    target_file = '/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/desktop/previous-versions/edge-releases-windows.md'

    # Read source file
    with open(source_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Translate line by line
    translated_lines = []
    for line in lines:
        translated = translate_line(line)
        translated_lines.append(translated)

    # Ensure target directory exists
    import os
    os.makedirs(os.path.dirname(target_file), exist_ok=True)

    # Write translated file
    with open(target_file, 'w', encoding='utf-8') as f:
        f.writelines(translated_lines)

    print(f"Translation completed. Output written to: {target_file}")
    print(f"Translated {len(lines)} lines")

if __name__ == '__main__':
    main()
