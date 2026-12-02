#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Docker Desktop Release Notes Translation Script
Translates English release notes to Chinese
"""

import re
import sys

# Translation mappings
TRANSLATIONS = {
    # Frontmatter
    'title: Docker Desktop release notes': 'title: Docker Desktop 发行说明',
    'description: Find the Docker Desktop release notes for Mac, Linux, and Windows.':
        'description: 查找 Mac、Linux 和 Windows 的 Docker Desktop 发行说明。',

    # Headers
    '# Docker Desktop release notes': '# Docker Desktop 发行说明',
    'Download Docker Desktop:': '下载 Docker Desktop:',

    # Section headers (keep HTML anchors)
    'New {': '新功能 {',
    'Updates {': '更新 {',
    'Bug fixes and enhancements {': '错误修复和增强 {',
    'Security {': '安全性 {',
    'Known issues': '已知问题',

    # Platform headers
    'For all platforms {': '所有平台 {',
    'For Mac {': 'Mac 平台 {',
    'For Windows {': 'Windows 平台 {',
    'For Linux {': 'Linux 平台 {',

    # Common phrases - actions
    'Fixed': '修复了',
    'Added': '添加了',
    'Improved': '改进了',
    'Removed': '移除了',
    'Updated': '更新了',
    'Addressed': '解决了',

    # Common technical terms
    ' bug ': ' 错误 ',
    ' issue ': ' 问题 ',
    ' crash ': ' 崩溃 ',
    ' error ': ' 错误 ',
    ' failure ': ' 失败 ',
    'installation': '安装',
    'update': '更新',
    'upgrade': '升级',
    'restart': '重启',
}

def translate_line(line):
    """Translate a single line, preserving formatting, links, and code"""

    # Don't translate these patterns
    if any([
        line.strip().startswith('---'),  # YAML frontmatter delimiters
        line.strip().startswith('outline:'),  # YAML keys
        line.strip() == '- 2',  # YAML values
        line.strip().startswith('*20'),  # Dates
        line.strip().startswith('- [Windows]'),  # Download links
        line.strip().startswith('- [Mac'),  # Download links
        line.strip().startswith('- [Linux'),  # Download links
        line.strip().startswith('## 4.'),  # Version numbers
        line.strip().startswith('- Docker '),  # Component versions
        line.strip().startswith('- [Docker '),  # Component version links
        line.strip().startswith('- `docker'),  # Docker commands
        line.strip().startswith('- runc'),  # Component versions
        line.strip().startswith('- Credential'),  # Component versions
        line.strip().startswith('- `kubectl`'),  # Component versions
        line.strip().startswith('- NVIDIA'),  # Component versions
        'github.com' in line and line.strip().startswith('- ['),  # GitHub links
        line.strip() == '',  # Empty lines
        line.strip().startswith('<!-- '),  # Comments
    ]):
        # Only translate specific frontmatter fields
        for en, zh in [
            ('title: Docker Desktop release notes', 'title: Docker Desktop 发行说明'),
            ('description: Find the Docker Desktop release notes for Mac, Linux, and Windows.',
             'description: 查找 Mac、Linux 和 Windows 的 Docker Desktop 发行说明。'),
        ]:
            if line.strip() == en:
                return zh + '\n'
        return line

    # Handle main header
    if line.strip() == '# Docker Desktop release notes':
        return '# Docker Desktop 发行说明\n'

    # Handle section headers with anchors
    for pattern, replacement in [
        (r'^### New \{#', r'### 新功能 {#'),
        (r'^### Updates \{#', r'### 更新 {#'),
        (r'^### Bug fixes and enhancements \{#', r'### 错误修复和增强 {#'),
        (r'^### Security \{#', r'### 安全性 {#'),
        (r'^### Known issues$', r'### 已知问题'),
        (r'^#### For all platforms \{#', r'#### 所有平台 {#'),
        (r'^#### For Mac \{#', r'#### Mac 平台 {#'),
        (r'^#### For Windows \{#', r'#### Windows 平台 {#'),
        (r'^#### For Linux \{#', r'#### Linux 平台 {#'),
        (r'^### Updates$', r'### 更新'),
        (r'^### Update$', r'### 更新'),
        (r'^### Bug fixes and enhancements$', r'### 错误修复和增强'),
        (r'^### Security$', r'### 安全性'),
        (r'^#### For all platforms$', r'#### 所有平台'),
        (r'^#### For Mac$', r'#### Mac 平台'),
        (r'^#### For Windows$', r'#### Windows 平台'),
        (r'^#### For Linux$', r'#### Linux 平台'),
    ]:
        if re.match(pattern, line):
            return re.sub(pattern, replacement, line)

    # Handle "Download Docker Desktop:"
    if line.strip() == 'Download Docker Desktop:':
        return '下载 Docker Desktop:\n'

    # Handle introductory paragraphs (between main header and first version)
    if not line.startswith('#') and not line.startswith('-') and not line.startswith('>') and len(line.strip()) > 20:
        # Translate common intro text
        if 'This page contains information about' in line:
            return '本页面包含 Docker Desktop 版本中新功能、改进、已知问题和错误修复的信息。\n'
        elif 'Releases are gradually rolled out' in line:
            return '版本会逐步发布以确保质量控制。如果您还无法使用最新版本,请耐心等待 — 更新通常会在发布日期后一周内提供。\n'
        elif 'Docker Desktop versions older than 6 months' in line:
            return 'Docker Desktop 版本如果距最新版本超过 6 个月,将无法下载。早期的发行说明可在我们的[文档存储库](https://github.com/docker/docs/tree/main/content/manuals/desktop/previous-versions)中找到。\n'
        elif 'For more frequently asked questions' in line:
            return '有关更多常见问题,请参阅[常见问题](/desktop/troubleshoot-and-support/faqs/releases)。\n'

    # Handle list items starting with technical actions
    if line.strip().startswith('- '):
        translated = line

        # Translate common starting patterns
        for en_start, zh_start in [
            ('- Fixed a bug where', '- 修复了一个错误:'),
            ('- Fixed an issue where', '- 修复了一个问题:'),
            ('- Fixed an edge case where', '- 修复了一个边缘情况:'),
            ('- Fixed a security vulnerability', '- 修复了一个安全漏洞'),
            ('- Fixed', '- 修复了'),
            ('- Added support for', '- 添加了对'),
            ('- Added a', '- 添加了一个'),
            ('- Added an', '- 添加了一个'),
            ('- Added the', '- 添加了'),
            ('- Added', '- 添加了'),
            ('- Improved', '- 改进了'),
            ('- Removed the', '- 移除了'),
            ('- Removed', '- 移除了'),
            ('- Updated the', '- 更新了'),
            ('- Updated', '- 更新了'),
            ('- Addressed', '- 解决了'),
            ('- Changed the', '- 更改了'),
            ('- Changed', '- 更改了'),
            ('- Stopped', '- 停止了'),
            ('- CLI plugin updates', '- CLI 插件更新'),
            ('- Clearing Gordon sessions', '- 清除 Gordon 会话'),
            ('- Containers and images are hidden', '- 容器和镜像被隐藏'),
            ('- Additional rebranding updates', '- 其他品牌重塑更新'),
            ('- The following Kubernetes images', '- 以下 Kubernetes 镜像'),
            ('- Docker Desktop has a new look', '- Docker Desktop 有了全新外观'),
        ]:
            if translated.strip().startswith(en_start):
                # For simple cases, do direct replacement
                if en_start in ['- Fixed', '- Added', '- Improved', '- Removed', '- Updated', '- Addressed'] and not any(x in en_start for x in ['where', 'support', ' a', ' an', ' the']):
                    translated = translated.replace(en_start + ' ', zh_start, 1)
                else:
                    translated = translated.replace(en_start, zh_start, 1)
                break

        # Translate common terms in context
        # Be careful with whole-word replacements to avoid breaking URLs or code
        replacements = [
            (r'\bissue\b', '问题'),
            (r'\bbug\b', '错误'),
            (r'\bcrash\b', '崩溃'),
            (r'\berror\b', '错误'),
            (r'\bfailure\b', '失败'),
            (r'\bwhen\b', '当'),
            (r'\bafter\b', '在'),
            (r'\bbefore\b', '在'),
            (r'\bwhile\b', '在'),
            (r'\bon systems\b', '在系统上'),
            (r'\bso that\b', '使得'),
            (r'\binstead of\b', '而不是'),
        ]

        # Apply replacements carefully to avoid code/URLs
        # Only apply to prose parts, not URLs, code blocks, paths

        return translated

    # Handle blockquotes (warnings, notes)
    if line.strip().startswith('>'):
        if '[!IMPORTANT]' in line:
            return '> [!IMPORTANT]\n'
        elif 'This fix is being rolled out' in line:
            return '> 此修复正在批量推出,各个 Docker Desktop 组件会逐个更新。即将发布的补丁版本将覆盖其余组件。我们建议您在每个补丁版本可用时立即更新。\n'
        elif 'Alternatively, as a workaround' in line:
            return '> 或者,作为替代方法,转到**设置** > **常规**,清除**使用 containerd 拉取和存储镜像**,然后选择**应用**。您的镜像随后将被恢复。在启用 containerd 镜像存储时拉取或构建的镜像将被隐藏,直到您重新打开该设置。\n'

    # For other lines, return as is
    return line


def translate_file(input_path, output_path):
    """Translate the entire file"""
    try:
        with open(input_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        translated_lines = []
        for i, line in enumerate(lines):
            translated = translate_line(line)
            translated_lines.append(translated)

            # Progress indicator
            if (i + 1) % 500 == 0:
                print(f"Processed {i + 1}/{len(lines)} lines...")

        # Write output
        with open(output_path, 'w', encoding='utf-8') as f:
            f.writelines(translated_lines)

        print(f"\nTranslation complete!")
        print(f"Input: {input_path}")
        print(f"Output: {output_path}")
        print(f"Total lines: {len(lines)}")

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    input_file = '/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/desktop/release-notes.md'
    output_file = '/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/desktop/release-notes.md'

    translate_file(input_file, output_file)
