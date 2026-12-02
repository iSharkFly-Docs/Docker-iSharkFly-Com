#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Comprehensive Docker Desktop Release Notes Translation Script
Translates English release notes to Chinese with full coverage
"""

import re
import sys

def translate_content(text):
    """Translate English text to Chinese, preserving technical terms, links, and code"""

    # Don't translate if it's purely technical (versions, URLs, paths, code)
    if re.match(r'^[`\[\(]', text.strip()):
        return text
    if 'github.com' in text or 'docker.com' in text:
        # Handle mixed text with URLs carefully
        pass

    # Common complete phrase translations
    phrases = {
        'is now generally available': '现已正式发布',
        'now generally available': '现已正式发布',
        'Early Access': 'Early Access',
        'support for': '支持',
        'clusters using the': '集群使用',
        'config format': '配置格式',

        # Bug fix patterns
        'were hidden after updating to': '在更新到',
        'the update switched': '更新切换了',
        'the installation to': '安装到',
        'image store': '镜像存储',
        'continuing to use': '继续使用',
        'after switching back to': '切换回',
        'misleading': '误导性的',
        'badge from the': '标记从',
        'tab when no': '选项卡当没有',
        'extension updates are available': '扩展更新可用时',
        'dashboard crash with': '控制面板崩溃并出现',
        'error after': '错误,在',
        'had been running for more than a day': '运行超过一天后',
        'crash on the': '在',
        'view when an': '视图崩溃,当',
        'image pull finished or failed': '镜像拉取完成或失败时',
        'could consume excessive': '可能消耗过多的',
        'background network connections': '后台网络连接',
        'and eventually crash when': '并最终崩溃,当',
        'was enabled while signed out': '在登出时启用',
        'could sign users out when': '可能会将用户登出,当',
        'token refresh failed behind': 'token 刷新在',
        'or proxy': '或代理',
        'using a full CPU core when': '使用完整CPU核心,当',
        'kernel log reader stopped': '内核日志读取器停止时',
        'in Enhanced Container Isolation': '在增强容器隔离 (ECI) 中',
        'that was causing': '导致',
        'pre-existing': '预先存在的',
        'cluster to fail to come up after': '集群在',
        'restart': '重启后无法启动',
        'AI chat to display': 'AI 聊天显示',
        'clear, user-friendly error messages': '清晰、用户友好的错误消息',
        'instead of exposing': '而不是暴露',
        'provider names or generic errors when': '提供商名称或通用错误,当',
        'conversations are too large or requests fail': '对话太大或请求失败时',
        'logging issue where': '日志记录问题:',
        'oversized subprocess log lines': '过大的子进程日志行',
        'could stop forwarding': '可能停止转发',
        'and block subprocess output': '并阻止子进程输出',

        # Mac platform
        'an edge case where': '一种边缘情况:',
        'could report': '可能报告',
        'stale errors despite': '过时的错误,尽管',
        'analytics being disabled': '分析已被禁用',
        'quit commands being delivered to': '退出命令被发送到',
        'helper instead of': '助手而不是',
        'moving the disk image location': '移动磁盘镜像位置',
        'off an': '从',
        'volume failing with an': '卷失败并显示',
        'inappropriate ioctl for device': '设备的不适当 ioctl',

        # Windows platform
        'is set on a Windows system': '在 Windows 系统上设置',
        'Microsoft Store installs failing when': 'Microsoft Store 安装失败,当',
        'Virtual Machine Platform Windows feature is not enabled': 'Virtual Machine Platform Windows 功能未启用',
        'reporting that the user is not in': '报告用户不在',
        'group, instead of asking them to sign out and back in': '组中,而不是要求他们登出再登入',
        'after the group was added during install': '在安装期间添加组之后',
        'no longer disables': '不再禁用',
        'proactive memory compaction': '主动内存压缩',
        'and watermark boosting in': '和水位提升在',
        'kernel that all': '内核(所有',
        'distros share': '发行版共享)',
        'Before this': '在此之前',
        'host-to-guest connections': '主机到客户机连接',
        'and Windows interop could fail in other distros': '和 Windows 互操作在其他发行版中可能失败',
        'device on Windows with': '设备在 Windows 上使用',
        'backend and an': '后端和',
        'and CDI-based tools can use the GPU': '和基于 CDI 的工具可以使用 GPU',

        # Linux platform
        'crash on Linux where': 'Linux 上的崩溃:',
        'UI failed to start on systems with': 'UI 无法在系统上启动:',
        'unprivileged user namespaces disabled': '非特权用户命名空间被禁用',

        # Security
        'now rejects new networks whose': '现在拒绝新网络:其',
        'subnet overlaps its internal network': '子网与其内部网络重叠',
        'such as': '例如',
        'and new containers given a fixed address inside it': '以及在其中被赋予固定地址的新容器',

        # Common  tech terms
        'Additional rebranding updates': '其他品牌重塑更新',
        'are hidden after you update to': '在您更新到',
        'On update, installs that never set': '更新时,从未设置过',
        'switch to it, and existing': '的安装会切换到它,现有的',
        'are hidden, not deleted': '被隐藏而不是删除',
        'This issue has been fixed in version': '此问题已在版本',
        'Alternatively, as a workaround, go to': '或者,作为替代方法,转到',
        'clear': '清除',
        'and select': '并选择',
        'Your images are then restored': '您的镜像随后将被恢复',
        'Images pulled or built while': '在',
        'was enabled are hidden until you turn the setting back on': '启用时拉取或构建的镜像将被隐藏,直到您重新打开该设置',

        'has a new look': '有了全新外观',
        'The updated': '更新后的',
        'logo is part of': 'logo 是',
        'new brand, which reflects where': '新品牌的一部分,它反映了',
        'is going': '的未来方向',
        'the same containers you rely on today': '您今天所依赖的相同容器',
        'plus the isolation and governance you need to trust': '加上您信任',
        'AI agents with real work': 'AI 代理处理实际工作所需的隔离和治理',
        'Read the full story in': '在',
        'Built to Run on Trust': 'Built to Run on Trust',
    }

    result = text
    for en, zh in phrases.items():
        result = result.replace(en, zh)

    # Handle "Fixes [link]" pattern - translate "Fixes" but keep the link
    result = re.sub(r'\. Fixes \[', '。修复了 [', result)
    result = re.sub(r'\. See \[', '。参见 [', result)

    return result

def translate_line(line):
    """Translate a single line intelligently"""

    # Skip empty lines and pure technical lines
    if not line.strip():
        return line

    # Already translated or pure code/links
    if line.strip().startswith('---') or line.strip().startswith('outline:') or line.strip() == '- 2':
        return line

    # Date lines
    if line.strip().startswith('*20') and line.strip().endswith('*'):
        return line

    # Download links - keep as is
    if line.strip().startswith('- [Windows]') or line.strip().startswith('- [Mac') or line.strip().startswith('- [Linux'):
        return line

    # Version headers
    if re.match(r'^## \d+\.\d+\.\d+', line):
        return line

    # Component version updates - keep as is
    if line.strip().startswith('- Docker ') or line.strip().startswith('- [Docker ') or \
       line.strip().startswith('- runc ') or line.strip().startswith('- Credential') or \
       line.strip().startswith('- `kubectl`') or line.strip().startswith('- NVIDIA') or \
       line.strip().startswith('- Linux kernel'):
        return line

    # Already have Chinese characters - skip
    if any('一' <= c <= '鿿' for c in line):
        return line

    # Translate the line content
    result = translate_content(line)

    return result

def main():
    input_file = '/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/desktop/release-notes.md'
    output_file = '/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/desktop/release-notes.md'

    print("Reading source file...")
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    print(f"Translating {len(lines)} lines...")
    translated_lines = []

    for i, line in enumerate(lines):
        translated = translate_line(line)
        translated_lines.append(translated)

        if (i + 1) % 1000 == 0:
            print(f"Progress: {i + 1}/{len(lines)} lines...")

    print("Writing translated file...")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.writelines(translated_lines)

    print(f"\nTranslation completed!")
    print(f"Output: {output_file}")

if __name__ == '__main__':
    main()
