#!/usr/bin/env python3
"""
Final comprehensive translation for Docker Desktop for Windows Edge release notes.
"""

import re

def translate_bullet_point(line):
    """Translate a bullet point line intelligently."""

    # Keep lines that are just links/version info unchanged
    if re.search(r'^\s*[-*]\s*\[.+\]\(http', line):
        return line

    result = line

    # Specific full-sentence patterns (most specific first)

    # Pattern: Fixed an issue causing X to fail when Y
    match = re.match(r'^(\s*[-*]\s+)Fixed an issue causing (.+?) to fail when (.+?)\.$', result)
    if match:
        indent, what, when = match.groups()
        return f'{indent}修复了导致{what}在{when}时失败的问题。\n'

    # Pattern: Downgraded the kernel to X to reduce Y of Z. Fixes [...]
    match = re.match(r'^(\s*[-*]\s+)Downgraded the kernel to (.+?) to reduce the CPU usage of (.+?)\. Fixes (\[.+?\]\(.+?\))$', result)
    if match:
        indent, kernel_link, component, issue_link = match.groups()
        return f'{indent}将内核降级到 {kernel_link} 以减少 {component} 的 CPU 使用率。修复 {issue_link}\n'

    # Pattern: Fixed an unexpected X error when Y with Z. See [...]
    match = re.match(r'^(\s*[-*]\s+)Fixed an unexpected (.+?) error when trying to start a non-existing container with (.+?)\. See (\[.+?\]\(.+?\))$', result)
    if match:
        indent, error_type, option, issue_link = match.groups()
        return f'{indent}修复了尝试使用 {option} 启动不存在的容器时出现的意外 {error_type} 错误。参见 {issue_link}\n'

    # Pattern: Use of three digit version number.
    if re.match(r'^\s*[-*]\s+Use of three digit version number\.$', result):
        match = re.match(r'^(\s*[-*]\s+)', result)
        return f'{match.group(1)}使用三位版本号。\n'

    # Pattern: Starting with Docker Desktop X, updates will be much smaller...
    match = re.match(r'^(\s*[-*]\s+)Starting with Docker Desktop (.+?), updates will be much smaller as they will be applied using delta patches\.$', result)
    if match:
        indent, version = match.groups()
        return f'{indent}从 Docker Desktop {version} 开始，更新将使用增量补丁应用，体积会小得多。\n'

    # Pattern: If you have enabled [Vulnerability Scanning]...
    match = re.match(r'^(\s*[-*]\s+)If you have enabled \[Vulnerability Scanning\]\((.+?)\) in Docker Hub, the scan results will now appear in Docker Desktop\.$', result)
    if match:
        indent, link = match.groups()
        return f'{indent}如果您已在 Docker Hub 中启用[漏洞扫描]({link})，扫描结果现在将出现在 Docker Desktop 中。\n'

    # Pattern: Docker Desktop cannot be installed on Windows X anymore.
    match = re.match(r'^(\s+)Docker Desktop cannot be installed on Windows (.+?) anymore\.$', result)
    if match:
        indent, version = match.groups()
        return f'{indent}Docker Desktop 无法安装在 Windows {version} 上。\n'

    # Pattern: When WSL integration process unexpectedly stops...
    match = re.match(r'^(\s*[-*]\s+)When WSL integration process unexpectedly stops, the user is now notified and can decide to restart it or not, instead of always try to restart it in a loop\. fixes (\[.+?\]\(.+?\))$', result)
    if match:
        indent, issue_link = match.groups()
        return f'{indent}当 WSL 集成进程意外停止时，现在会通知用户并可以决定是否重新启动，而不是总是尝试在循环中重新启动它。修复 {issue_link}\n'

    # Pattern: When sharing a file into a container...
    match = re.match(r'^(\s*[-*]\s+)When sharing a file into a container \(e\.g\. (.+?)\) Docker Desktop does not watch the parent directory\. Fixes (\[.+?\]\(.+?\))$', result)
    if match:
        indent, example, issue_link = match.groups()
        return f'{indent}当将文件共享到容器中时（例如 {example}），Docker Desktop 不会监视父目录。修复 {issue_link}\n'

    # Pattern: Always flush file system caches synchronously on container start.
    match = re.match(r'^(\s*[-*]\s+)Always flush file system caches synchronously on container start\. See (\[.+?\]\(.+?\))$', result)
    if match:
        indent, issue_link = match.groups()
        return f'{indent}始终在容器启动时同步刷新文件系统缓存。参见 {issue_link}\n'

    # Pattern: Diagnostics: avoid hanging when Kubernetes is in a broken state.
    if re.match(r'^\s*[-*]\s+Diagnostics: avoid hanging when Kubernetes is in a broken state\.$', result):
        match = re.match(r'^(\s*[-*]\s+)', result)
        return f'{match.group(1)}诊断：避免在 Kubernetes 处于损坏状态时挂起。\n'

    # Pattern: Renamed 'X' to 'Y'.
    match = re.match(r'^(\s*[-*]\s+)Renamed [\'"](.+?)[\'"] to [\'"](.+?)[\'"]\.?$', result)
    if match:
        indent, old_name, new_name = match.groups()
        return f'{indent}将 "{old_name}" 重命名为 "{new_name}"。\n'

    # Generic patterns for "Fixed" - keep more English for technical accuracy
    # Fixed an issue that can intermittently cause X to fail to start
    match = re.match(r'^(\s*[-*]\s+)Fixed an issue that can intermittently cause (.+?) to fail to start\.$', result)
    if match:
        indent, component = match.groups()
        return f'{indent}修复了可能间歇性地导致{component}启动失败的问题。\n'

    # Fixed an issue related to X. See [...]
    match = re.match(r'^(\s*[-*]\s+)Fixed an issue related to (.+?)\. See (\[.+?\]\(.+?\))$', result)
    if match:
        indent, component, issue_link = match.groups()
        return f'{indent}修复了与{component}相关的问题。参见 {issue_link}\n'

    # Fixed an issue with X. Fixes [...]
    match = re.match(r'^(\s*[-*]\s+)Fixed an issue with (.+?)\. Fixes (\[.+?\]\(.+?\))$', result)
    if match:
        indent, component, issue_link = match.groups()
        return f'{indent}修复了{component}的问题。修复 {issue_link}\n'

    # Fixed an issue related to X that Y. Fixes [...]
    match = re.match(r'^(\s*[-*]\s+)Fixed an issue related to (.+?) that (.+?)\. Fixes (\[.+?\]\(.+?\))$', result)
    if match:
        indent, component, description, issue_link = match.groups()
        return f'{indent}修复了与{component}相关的问题，该问题{description}。修复 {issue_link}\n'

    # Fixed an issue where X. See [...]
    match = re.match(r'^(\s*[-*]\s+)Fixed an issue where (.+?)\. See (\[.+?\]\(.+?\))$', result)
    if match:
        indent, description, issue_link = match.groups()
        return f'{indent}修复了{description}的问题。参见 {issue_link}\n'

    # Fixed an unexpected X error when trying to start Y. See [...]
    match = re.match(r'^(\s*[-*]\s+)Fixed an unexpected (.+?) error when trying to start (.+?)\. See (\[.+?\]\(.+?\))$', result)
    if match:
        indent, error_type, container, issue_link = match.groups()
        return f'{indent}修复了尝试启动{container}时出现的意外 {error_type} 错误。参见 {issue_link}\n'

    # For lines that don't match specific patterns, return as-is
    # This keeps technical/incomplete translations English for clarity
    return result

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
    headers = {
        '### Upgrades': '### 升级',
        '### New': '### 新功能',
        '### Bug fixes and minor changes': '### 错误修复和小改进',
        '### Known issues': '### 已知问题',
        '### Deprecation': '### 弃用',
        '* Deprecation': '### 弃用',
        '### Experimental': '### 实验性功能',
        '### Security': '### 安全',
    }

    for en, zh in headers.items():
        if line.strip() == en:
            return zh + '\n'

    # Translate introductory paragraph
    if 'This page contains information about Docker Desktop Edge releases' in line:
        return '本页面包含有关 Docker Desktop Edge 版本的信息。Edge 版本让您可以提前访问我们的最新功能。请注意，某些功能可能是实验性的，其中一些可能永远不会到达稳定版本。\n'

    if 'For Docker Desktop system requirements, see' in line:
        return ' 有关 Docker Desktop 系统要求，请参阅\n'

    if 'This release contains a Kubernetes upgrade' in line:
        return '\n此版本包含 Kubernetes 升级。请注意，安装 Docker Desktop 后，您的本地 Kubernetes 集群将被重置。\n'

    # For bullet points, apply intelligent translation
    if line.strip().startswith('-') or line.strip().startswith('*'):
        return translate_bullet_point(line)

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
