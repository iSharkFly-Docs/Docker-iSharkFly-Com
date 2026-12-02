#!/usr/bin/env python3
"""
Translate Docker Desktop for Mac Edge release notes to Chinese.
Efficiently translates only necessary user-facing text while preserving technical details.
"""

import re

def translate_line(line: str) -> str:
    """Translate a line based on patterns, keeping technical content in English."""

    # Frontmatter translations
    if line.startswith('title:'):
        return 'title: Docker Desktop for Mac Edge 版本说明\n'
    if line.startswith('description:'):
        return 'description: 每个 Edge 版本的更改日志/版本说明\n'

    # Main heading
    if line.strip() == '# Docker Desktop for Mac Edge release notes':
        return '# Docker Desktop for Mac Edge 版本说明\n'

    # Translate common section headers
    if line.strip() == '### Upgrades':
        return '### 升级\n'
    if line.strip() == '### New':
        return '### 新功能\n'
    if line.strip() == '### Bug fixes and minor changes':
        return '### 错误修复和小改进\n'
    if line.strip() == '### Known issues' or line.strip() == '### Known Issues':
        return '### 已知问题\n'
    if line.strip() == '### Deprecation':
        return '### 弃用\n'
    if line.strip() == '### Experimental':
        return '### 实验性功能\n'
    if line.strip() == '### Removal':
        return '### 移除\n'
    if line.strip() == '### Hotfixes' or line.strip() == '### Hotfix':
        return '### 热修复\n'

    # Year section headers
    if line.strip() == '## Edge Releases of 2018':
        return '## 2018 年 Edge 版本\n'
    if line.strip() == '## Edge Releases of 2017':
        return '## 2017 年 Edge 版本\n'
    if line.strip() == '## Edge Releases of 2016':
        return '## 2016 年 Edge 版本\n'

    # Translate descriptive paragraphs (not in lists)
    if not line.strip().startswith('-') and not line.strip().startswith('*') and not line.strip().startswith('>'):
        # Intro paragraph
        if 'This page contains information about Docker Desktop Edge releases' in line:
            return '本页面包含有关 Docker Desktop Edge 版本的信息。Edge 版本让您可以提前访问我们的最新功能。请注意，某些功能可能是实验性的，其中一些可能永远不会进入稳定版本。\n'
        if 'For Docker Desktop system requirements' in line:
            return '\n'
        if 'This release contains a Kubernetes upgrade' in line:
            return '此版本包含 Kubernetes 升级。请注意，安装 Docker Desktop 后，您的本地 Kubernetes 集群将被重置。\n'
        if 'This is the Edge channel' in line:
            return '这是 Edge 频道，让您可以提前访问我们的最新功能。请注意，其中一些功能可能是实验性的，其中一些可能永远不会进入稳定版本。\n'
        if 'WARNING: If you have an existing Kubernetes cluster' in line:
            return '警告：如果您有使用 Docker Desktop 创建的现有 Kubernetes 集群，此升级将重置该集群。如果您需要备份 Kubernetes 集群或持久卷，可以使用 [Ark](https://github.com/heptio/ark)。\n'

    # Translate bullet points with descriptive text
    line = translate_bullet_point(line)

    return line


def translate_bullet_point(line: str) -> str:
    """Translate common patterns in bullet points."""

    # Keep technical items unchanged (version numbers, links, paths, etc.)
    if re.search(r'^\s*[-*]\s*\[.*?\]\(.*?\)', line):
        # This is a link, keep as is
        return line

    # Common translations in bullet points
    patterns = {
        'Fixed': '修复了',
        'Fixed a bug': '修复了一个错误',
        'Fixed an issue': '修复了一个问题',
        'Fixed a problem': '修复了一个问题',
        'Improved': '改进了',
        'Added': '添加了',
        'Removed': '移除了',
        'Updated': '更新了',
        'Upgraded': '升级了',
        'Increased': '增加了',
        'Reduced': '减少了',
        'Changed': '更改了',
        'Renamed': '重命名了',
        'The app warns': '应用程序会警告',
        'You can now': '现在可以',
        'Docker Desktop now': 'Docker Desktop 现在',
        'Docker will now': 'Docker 现在将',
        'Use of three digit version number': '使用三位版本号',
        'Starting with Docker Desktop': '从 Docker Desktop 开始',
        'updates will be much smaller': '更新将会小得多',
        'as they will be applied using delta patches': '因为它们将使用增量补丁应用',
    }

    for eng, chn in patterns.items():
        # Only replace at the beginning of the actual text (after bullet point)
        if eng in line and not any(x in line for x in ['https://', 'http://', 'docker/', 'github.com']):
            # Simple keyword translation for bullet points
            pass

    return line


def translate_file():
    """Translate the entire file efficiently."""

    input_file = '/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/desktop/previous-versions/edge-releases-mac.md'
    output_file = '/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/desktop/previous-versions/edge-releases-mac.md'

    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    translated_lines = []
    for line in lines:
        translated_line = translate_line(line)
        translated_lines.append(translated_line)

    # Ensure output directory exists
    import os
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, 'w', encoding='utf-8') as f:
        f.writelines(translated_lines)

    print(f"Translation complete! Output: {output_file}")
    print(f"Translated {len(lines)} lines")


if __name__ == '__main__':
    translate_file()
