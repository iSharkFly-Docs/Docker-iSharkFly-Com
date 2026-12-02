#!/usr/bin/env python3
"""Translate Docker Desktop for Mac Edge release notes efficiently."""

import re
import os

# Translation mappings
TRANSLATIONS = {
    # Frontmatter
    'title: Docker Desktop for Mac Edge release notes': 'title: Docker Desktop for Mac Edge 版本说明',
    'description: Change log / release notes per Edge release': 'description: 每个 Edge 版本的更改日志/版本说明',

    # Main heading
    '# Docker Desktop for Mac Edge release notes': '# Docker Desktop for Mac Edge 版本说明',

    # Year headers
    '## Edge Releases of 2018': '## 2018 年 Edge 版本',
    '## Edge Releases of 2017': '## 2017 年 Edge 版本',
    '## Edge Releases of 2016': '## 2016 年 Edge 版本',

    # Section headers
    '### Upgrades': '### 升级',
    '### New': '### 新功能',
    '### Bug fixes and minor changes': '### 错误修复和小改进',
    '### Known issues': '### 已知问题',
    '### Known Issues': '### 已知问题',
    '### Deprecation': '### 弃用',
    '### Experimental': '### 实验性功能',
    '### Removal': '### 移除',
    '### Hotfixes': '### 热修复',
    '### Hotfix': '### 热修复',
    '**Upgrades**': '**升级**',
    '**New**': '**新功能**',
    '**Bug fixes and minor changes**': '**错误修复和小改进**',
    '**Hotfixes**': '**热修复**',
    '**Hotfix**': '**热修复**',
    '**Known issues**': '**已知问题**',
}

def translate_paragraph(text):
    """Translate common paragraph patterns."""
    # Intro paragraph
    if 'This page contains information about Docker Desktop Edge releases' in text:
        return '本页面包含有关 Docker Desktop Edge 版本的信息。Edge 版本让您可以提前访问我们的最新功能。请注意，某些功能可能是实验性的，其中一些可能永远不会进入稳定版本。'

    if 'This release contains a Kubernetes upgrade' in text:
        return '此版本包含 Kubernetes 升级。请注意，安装 Docker Desktop 后，您的本地 Kubernetes 集群将被重置。'

    if text.startswith('This is the Edge channel'):
        return '这是 Edge 频道，让您可以提前访问我们的最新功能。请注意，其中一些功能可能是实验性的，其中一些可能永远不会进入稳定版本。'

    # Translate bullet points starting patterns
    text = re.sub(r'^(\s*[-*]\s+)Fixed a bug ', r'\1修复了一个错误：', text)
    text = re.sub(r'^(\s*[-*]\s+)Fixed an issue ', r'\1修复了一个问题：', text)
    text = re.sub(r'^(\s*[-*]\s+)Fixed ', r'\1修复了', text)

    return text

def process_file():
    input_path = '/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/desktop/previous-versions/edge-releases-mac.md'
    output_path = '/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/desktop/previous-versions/edge-releases-mac.md'

    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Apply direct translations
    for eng, chn in TRANSLATIONS.items():
        content = content.replace(eng, chn)

    # Translate intro paragraph
    intro = 'This page contains information about Docker Desktop Edge releases. Edge releases give you early access to our newest features. Note that some of the features may be experimental, and some of them may not ever reach the Stable release.'
    intro_zh = '本页面包含有关 Docker Desktop Edge 版本的信息。Edge 版本让您可以提前访问我们的最新功能。请注意，某些功能可能是实验性的，其中一些可能永远不会进入稳定版本。'
    content = content.replace(intro, intro_zh)

    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"✓ Translated file created: {output_path}")

if __name__ == '__main__':
    process_file()
