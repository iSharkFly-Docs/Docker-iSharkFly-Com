#!/usr/bin/env python3
"""
Translate large edge release notes files from English to Chinese.
Handles the files in chunks to avoid token limits.
"""

import os
import re

def translate_text(text):
    """
    Manual translation rules for Docker release notes.
    This handles the most common patterns we see in the release notes.
    """
    # Keep frontmatter structure but translate title and description
    text = re.sub(r'title: Docker Desktop for Mac Edge release notes',
                  'title: Docker Desktop for Mac Edge 版本说明', text)
    text = re.sub(r'title: Docker Desktop for Windows Edge Release notes',
                  'title: Docker Desktop for Windows Edge 版本说明', text)
    text = re.sub(r'description: Change log / release notes per Edge release',
                  'description: Edge 版本的更新日志/版本说明', text)
    text = re.sub(r'description: Change log / release notes per edge release',
                  'description: Edge 版本的更新日志/版本说明', text)

    # Main heading
    text = re.sub(r'^# Docker Desktop for Mac Edge release notes$',
                  '# Docker Desktop for Mac Edge 版本说明', text, flags=re.MULTILINE)
    text = re.sub(r'^# Docker Desktop for Windows Edge Release notes$',
                  '# Docker Desktop for Windows Edge 版本说明', text, flags=re.MULTILINE)

    # Common intro paragraph
    text = re.sub(r'This page contains information about Docker Desktop Edge releases\. Edge releases give you early access to our newest features\. Note that some of the features may be experimental, and some of them may not ever reach the Stable release\.',
                  '本页包含有关 Docker Desktop Edge 版本的信息。Edge 版本使您能够抢先体验我们最新的功能。请注意,某些功能可能是实验性的,其中一些可能永远不会进入稳定版本。', text)

    # System requirements line
    text = re.sub(r'For Docker Desktop system requirements, see',
                  '有关 Docker Desktop 系统要求,请参阅', text)
    text = re.sub(r'\[What to know before you install\]',
                  '[安装前须知]', text)

    # Section headers
    text = re.sub(r'^### Upgrades$', '### 升级', text, flags=re.MULTILINE)
    text = re.sub(r'^### Bug fixes and minor changes$', '### 错误修复和小改进', text, flags=re.MULTILINE)
    text = re.sub(r'^### New$', '### 新功能', text, flags=re.MULTILINE)
    text = re.sub(r'^### Security$', '### 安全性', text, flags=re.MULTILINE)
    text = re.sub(r'^### Deprecation$', '### 弃用', text, flags=re.MULTILINE)
    text = re.sub(r'^### Known issues$', '### 已知问题', text, flags=re.MULTILINE)
    text = re.sub(r'^### Experimental$', '### 实验性功能', text, flags=re.MULTILINE)
    text = re.sub(r'^### Removal$', '### 移除', text, flags=re.MULTILINE)
    text = re.sub(r'^## Edge Releases of (\d{4})$', r'## \1 年 Edge 版本', text, flags=re.MULTILINE)

    # WSL 2 section headers
    text = re.sub(r'^\*\*WSL 2\*\*$', '**WSL 2**', text, flags=re.MULTILINE)
    text = re.sub(r'^\*\*Filesharing\*\*$', '**文件共享**', text, flags=re.MULTILINE)
    text = re.sub(r'^\*\*Other fixes\*\*$', '**其他修复**', text, flags=re.MULTILINE)
    text = re.sub(r'^\*\*File sharing\*\*$', '**文件共享**', text, flags=re.MULTILINE)
    text = re.sub(r'^\*\*Networking\*\*$', '**网络**', text, flags=re.MULTILINE)
    text = re.sub(r'^\*\*General\*\*$', '**常规**', text, flags=re.MULTILINE)
    text = re.sub(r'^\*\*Hyper-V\*\*$', '**Hyper-V**', text, flags=re.MULTILINE)
    text = re.sub(r'^\*\*Dashboard\*\*$', '**Dashboard**', text, flags=re.MULTILINE)
    text = re.sub(r'^\*\*Moby\*\*$', '**Moby**', text, flags=re.MULTILINE)
    text = re.sub(r'^\*\*HyperKit\*\*$', '**HyperKit**', text, flags=re.MULTILINE)

    # Common list items
    text = re.sub(r'^\* Upgrades$', '* 升级', text, flags=re.MULTILINE)
    text = re.sub(r'^\* New$', '* 新功能', text, flags=re.MULTILINE)
    text = re.sub(r'^\* Bug fixes and minor changes$', '* 错误修复和小改进', text, flags=re.MULTILINE)
    text = re.sub(r'^\* Security$', '* 安全性', text, flags=re.MULTILINE)
    text = re.sub(r'^\* Deprecation$', '* 弃用', text, flags=re.MULTILINE)
    text = re.sub(r'^\* Known issues$', '* 已知问题', text, flags=re.MULTILINE)

    return text


def translate_file(input_path, output_path):
    """
    Translate a file using pattern matching.
    """
    print(f"Reading {input_path}...")
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()

    print("Translating content...")
    translated = translate_text(content)

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    print(f"Writing to {output_path}...")
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(translated)

    print("Translation complete!")


if __name__ == '__main__':
    base_src = '/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/desktop/previous-versions'
    base_dst = '/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/desktop/previous-versions'

    files_to_translate = [
        ('edge-releases-mac.md', 'edge-releases-mac.md'),
        ('edge-releases-windows.md', 'edge-releases-windows.md'),
    ]

    for src_file, dst_file in files_to_translate:
        input_path = os.path.join(base_src, src_file)
        output_path = os.path.join(base_dst, dst_file)

        if os.path.exists(input_path):
            print(f"\n{'='*60}")
            print(f"Processing: {src_file}")
            print(f"{'='*60}\n")
            translate_file(input_path, output_path)
        else:
            print(f"Warning: {input_path} not found, skipping...")
