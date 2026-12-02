#!/usr/bin/env python3
"""
手动翻译 Docker Engine 发布说明
这个脚本提供了一个基础框架用于翻译大型Markdown文件
"""

import os
import re

def translate_frontmatter(text):
    """翻译frontmatter"""
    text = text.replace('title: Docker Engine version 28 release notes',
                       'title: Docker Engine 28 版本发布说明')
    text = text.replace('title: Docker Engine version 29 release notes',
                       'title: Docker Engine 29 版本发布说明')
    text = text.replace('title: Docker Engine prior releases',
                       'title: Docker Engine 早期版本')
    text = text.replace('description: Learn about the new features, bug fixes, and breaking changes for Docker Engine',
                       'description: 了解 Docker Engine 的新功能、错误修复和重大变更')
    text = text.replace('description: Release notes for Docker CE',
                       'description: Docker CE 发布说明')
    return text

def translate_common_terms(text):
    """翻译常见术语"""
    translations = {
        'Bug fixes and enhancements': '错误修复和增强',
        'Packaging updates': '打包更新',
        'Networking': '网络',
        'API': 'API',
        'Go SDK': 'Go SDK',
        'Deprecations': '弃用',
        'Security': '安全',
        'Rootless': 'Rootless 模式',
        'Runtime': '运行时',
        'New': '新功能',
    }

    for en, zh in translations.items():
        # 只翻译标题
        text = re.sub(f'### {en}\\n', f'### {zh}\\n', text)
        text = re.sub(f'## {en}\\n', f'## {zh}\\n', text)

    return text

def translate_warnings(text):
    """翻译警告信息"""
    text = re.sub(r'> \[!CAUTION\]', '> [!CAUTION]', text)
    text = re.sub(r'> \[!WARNING\]', '> [!WARNING]', text)
    text = re.sub(r'> \[!NOTE\]', '> [!NOTE]', text)
    text = re.sub(r'> \[!IMPORTANT\]', '> [!IMPORTANT]', text)

    return text

def process_file(source_path, target_path):
    """处理文件翻译"""
    print(f"读取: {source_path}")

    with open(source_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 应用翻译
    content = translate_frontmatter(content)
    content = translate_common_terms(content)
    content = translate_warnings(content)

    # 确保目标目录存在
    os.makedirs(os.path.dirname(target_path), exist_ok=True)

    # 写入目标文件
    print(f"写入: {target_path}")
    with open(target_path, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"完成: {target_path}")

if __name__ == '__main__':
    base_dir = '/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com'

    files = [
        ('src/engine/release-notes/28.md', 'i18n/zh/engine/release-notes/28.md'),
        ('src/engine/release-notes/29.md', 'i18n/zh/engine/release-notes/29.md'),
        ('src/engine/release-notes/prior-releases.md', 'i18n/zh/engine/release-notes/prior-releases.md'),
    ]

    for source_rel, target_rel in files:
        source = os.path.join(base_dir, source_rel)
        target = os.path.join(base_dir, target_rel)
        try:
            process_file(source, target)
        except Exception as e:
            print(f"错误处理 {source}: {e}")
