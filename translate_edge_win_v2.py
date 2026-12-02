#!/usr/bin/env python3
"""
Improved translation for Docker Desktop for Windows Edge release notes.
Translates user-facing text while preserving technical content.
"""

import re

def translate_bullet_point(line):
    """Translate a bullet point line intelligently."""

    # Keep lines that are just links/version info unchanged
    if re.search(r'^\s*[-*]\s*\[.+\]\(http', line):
        return line

    result = line

    # Specific full-line translations
    patterns = [
        (r'^(\s*[-*]\s+)Use of three digit version number\.$',
         r'\1使用三位版本号。'),
        (r'^(\s*[-*]\s+)Starting with Docker Desktop (.+?), updates will be much smaller as they will be applied using delta patches\.$',
         r'\1从 Docker Desktop \2 开始，更新将使用增量补丁应用，体积会小得多。'),
        (r'^(\s*[-*]\s+)Always flush file system caches synchronously on container start\. See',
         r'\1始终在容器启动时同步刷新文件系统缓存。参见'),
        (r'^(\s*[-*]\s+)When sharing a file into a container \(e\.g\. `docker run -v ~/\.gitconfig`\) Docker Desktop does not watch the parent directory\. Fixes',
         r'\1当将文件共享到容器中时（例如 `docker run -v ~/.gitconfig`），Docker Desktop 不会监视父目录。修复'),
        (r'^(\s*[-*]\s+)When WSL integration process unexpectedly stops, the user is now notified and can decide to restart it or not, instead of always try to restart it in a loop\. fixes',
         r'\1当 WSL 集成进程意外停止时，现在会通知用户并可以决定是否重新启动，而不是总是尝试在循环中重新启动它。修复'),
        (r'^(\s*[-*]\s+)Diagnostics: avoid hanging when Kubernetes is in a broken state\.$',
         r'\1诊断：避免在 Kubernetes 处于损坏状态时挂起。'),
        (r'^(\s*[-*]\s+)If you have enabled \[Vulnerability Scanning\]\((.+?)\) in Docker Hub, the scan results will now appear in Docker Desktop\.$',
         r'\1如果您已在 Docker Hub 中启用[漏洞扫描](\2)，扫描结果现在将出现在 Docker Desktop 中。'),
        (r'(\s+)Docker Desktop cannot be installed on Windows (.+?) anymore\.$',
         r'\1Docker Desktop 无法安装在 Windows \2 上。'),
        (r'^(\s*[-*]\s+)Renamed [\'"](.+?)[\'"] to [\'"](.+?)[\'"]',
         r'\1将 "\2" 重命名为 "\3"'),
    ]

    for pattern, replacement in patterns:
        if re.search(pattern, result):
            result = re.sub(pattern, replacement, result)
            return result

    # Partial translations for "Fixed" sentences
    # Fixed an issue causing X -> 修复了导致 X 的问题
    result = re.sub(r'^(\s*[-*]\s+)Fixed an issue causing (.+?)(\. (?:Fixes?|See) \[|$)',
                   r'\1修复了导致\2的问题\3', result)

    # Fixed an issue related to X -> 修复了与 X 相关的问题
    result = re.sub(r'^(\s*[-*]\s+)Fixed an issue related to (.+?)(\. (?:Fixes?|See) \[|$)',
                   r'\1修复了与\2相关的问题\3', result)

    # Fixed an issue where/that/with X -> 修复了 X 的问题
    result = re.sub(r'^(\s*[-*]\s+)Fixed an issue (?:where|that|with) (.+?)(\. (?:Fixes?|See) \[|$)',
                   r'\1修复了\2的问题\3', result)

    # Fixed an unexpected X -> 修复了意外的 X
    result = re.sub(r'^(\s*[-*]\s+)Fixed an unexpected (.+?)(\. (?:Fixes?|See) \[|$)',
                   r'\1修复了意外的\2\3', result)

    # Fixed a bug X -> 修复了 X 错误
    result = re.sub(r'^(\s*[-*]\s+)Fixed a bug (.+?)(\. (?:Fixes?|See) \[|$)',
                   r'\1修复了\2错误\3', result)

    # Fixed a rare X -> 修复了罕见的 X
    result = re.sub(r'^(\s*[-*]\s+)Fixed a rare (.+?)(\. (?:Fixes?|See) \[|$)',
                   r'\1修复了罕见的\2\3', result)

    # Addressed/Resolved an issue
    result = re.sub(r'^(\s*[-*]\s+)(?:Addressed|Resolved) an issue (.+?)(\. (?:Fixes?|See) \[|$)',
                   r'\1解决了\2的问题\3', result)

    # Downgraded the kernel to X to reduce Y
    result = re.sub(r'^(\s*[-*]\s+)Downgraded the kernel to (.+?) to reduce (.+?)(\. (?:Fixes?|See) \[|$)',
                   r'\1将内核降级到\2以减少\3\4', result)

    # Clean up "Fixes/See" references
    result = re.sub(r'\. Fixes \[', '。修复 [', result)
    result = re.sub(r'\. See \[', '。参见 [', result)
    result = re.sub(r'\. fixes \[', '。修复 [', result)
    result = re.sub(r', fixes \[', '，修复 [', result)

    # Translate common words in remaining English text
    result = re.sub(r' the CPU usage', ' CPU 使用率', result)
    result = re.sub(r' of hyperkit', ' 的 hyperkit', result)
    result = re.sub(r'the background update', '后台更新', result)
    result = re.sub(r' the current user is not an administrator', '当前用户不是管理员', result)
    result = re.sub(r'the WSL 2 backend', 'WSL 2 后端', result)
    result = re.sub(r' may fail to load', '可能无法加载', result)
    result = re.sub(r'some network plugins', '某些网络插件', result)
    result = re.sub(r' provoking a crash', '导致崩溃', result)
    result = re.sub(r' the Docker daemon', ' Docker 守护进程', result)
    result = re.sub(r' a non-existing container', '不存在的容器', result)
    result = re.sub(r' container logs', '容器日志', result)
    result = re.sub(r' lag under heavy load', '在重负载下延迟', result)
    result = re.sub(r' can intermittently cause', '可能间歇性地导致', result)
    result = re.sub(r' to fail to start', '启动失败', result)
    result = re.sub(r' NFS mounting', ' NFS 挂载', result)
    result = re.sub(r' http proxy exclude lists containing entries such as', ' http 代理排除列表包含条目，如', result)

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
    if line.strip() == '### Upgrades':
        return '### 升级\n'
    if line.strip() == '### New':
        return '### 新功能\n'
    if line.strip() == '### Bug fixes and minor changes':
        return '### 错误修复和小改进\n'
    if line.strip() == '### Known issues':
        return '### 已知问题\n'
    if line.strip() == '### Deprecation':
        return '### 弃用\n'
    if line.strip() == '* Deprecation':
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
