#!/usr/bin/env python3
"""
翻译 Docker CLI 文档 (第 201-250 个文件)
"""

import os
import re
import anthropic
from pathlib import Path

# 初始化 Anthropic 客户端
client = anthropic.Anthropic()

# 源目录和目标目录
SOURCE_BASE = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/reference/cli/docker"
TARGET_BASE = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/reference/cli/docker"

# 要翻译的文件列表
FILES_TO_TRANSLATE = [
    "mcp/catalog/create.md",
    "mcp/catalog/index.md",
    "mcp/catalog/list.md",
    "mcp/catalog/ls.md",
    "mcp/catalog/pull.md",
    "mcp/catalog/push.md",
    "mcp/catalog/remove.md",
    "mcp/catalog/rm.md",
    "mcp/catalog/server/add.md",
    "mcp/catalog/server/index.md",
    "mcp/catalog/server/inspect.md",
    "mcp/catalog/server/ls.md",
    "mcp/catalog/server/remove.md",
    "mcp/catalog/show.md",
    "mcp/catalog/tag.md",
    "mcp/client/connect.md",
    "mcp/client/disconnect.md",
    "mcp/client/index.md",
    "mcp/client/ls.md",
    "mcp/feature/disable.md",
    "mcp/feature/enable.md",
    "mcp/feature/index.md",
    "mcp/feature/list.md",
    "mcp/feature/ls.md",
    "mcp/gateway/index.md",
    "mcp/gateway/run.md",
    "mcp/index.md",
    "mcp/profile/config.md",
    "mcp/profile/create.md",
    "mcp/profile/export.md",
    "mcp/profile/import.md",
    "mcp/profile/index.md",
    "mcp/profile/list.md",
    "mcp/profile/pull.md",
    "mcp/profile/push.md",
    "mcp/profile/remove.md",
    "mcp/profile/server/add.md",
    "mcp/profile/server/index.md",
    "mcp/profile/server/ls.md",
    "mcp/profile/server/remove.md",
    "mcp/profile/show.md",
    "mcp/profile/tools.md",
    "mcp/secret/index.md",
    "mcp/secret/ls.md",
    "mcp/secret/rm.md",
    "mcp/secret/set.md",
    "mcp/server/index.md",
    "mcp/server/init.md",
    "mcp/tools/call.md",
    "mcp/tools/count.md",
]


def extract_frontmatter(content):
    """提取 frontmatter 和正文"""
    if content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            return parts[1].strip(), parts[2].strip()
    return None, content


def translate_text(text, context=""):
    """使用 Claude API 翻译文本"""
    try:
        message = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=16000,
            messages=[{
                "role": "user",
                "content": f"""你是一个专业的 Docker 技术文档翻译专家。请将以下英文内容翻译成中文。

翻译要求：
1. 保持专业的技术术语翻译
2. 保留所有 Markdown 格式
3. 保留所有代码块不翻译
4. 保留所有链接路径不变
5. 翻译要流畅自然，符合中文表达习惯
6. 对于命令、参数名等技术标识符保持原文

{context}

需要翻译的内容：
{text}

请只返回翻译后的内容，不要添加任何解释。"""
            }]
        )
        return message.content[0].text.strip()
    except Exception as e:
        print(f"翻译错误: {e}")
        return text


def translate_frontmatter(frontmatter):
    """翻译 frontmatter 中的 title 和 description"""
    lines = frontmatter.split('\n')
    translated_lines = []

    for line in lines:
        if line.startswith('title:'):
            # 提取 title 值
            title_match = re.match(r'^title:\s*(.+)$', line)
            if title_match:
                title_value = title_match.group(1).strip()
                # 如果有引号，去掉引号翻译后再加回去
                if title_value.startswith('"') and title_value.endswith('"'):
                    title_text = title_value[1:-1]
                    translated_title = translate_text(title_text, "这是文档标题")
                    translated_lines.append(f'title: "{translated_title}"')
                else:
                    translated_title = translate_text(title_value, "这是文档标题")
                    translated_lines.append(f'title: {translated_title}')
            else:
                translated_lines.append(line)
        elif line.startswith('description:'):
            # 提取 description 值
            desc_match = re.match(r'^description:\s*(.+)$', line)
            if desc_match:
                desc_value = desc_match.group(1).strip()
                # 如果有引号，去掉引号翻译后再加回去
                if desc_value.startswith('"') and desc_value.endswith('"'):
                    desc_text = desc_value[1:-1]
                    translated_desc = translate_text(desc_text, "这是文档描述")
                    translated_lines.append(f'description: "{translated_desc}"')
                else:
                    translated_desc = translate_text(desc_value, "这是文档描述")
                    translated_lines.append(f'description: {translated_desc}')
            else:
                translated_lines.append(line)
        else:
            translated_lines.append(line)

    return '\n'.join(translated_lines)


def translate_file(source_file, target_file):
    """翻译单个文件"""
    print(f"翻译: {source_file}")

    # 读取源文件
    with open(source_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 提取 frontmatter 和正文
    frontmatter, body = extract_frontmatter(content)

    # 翻译 frontmatter
    translated_frontmatter = None
    if frontmatter:
        translated_frontmatter = translate_frontmatter(frontmatter)

    # 翻译正文
    translated_body = translate_text(body, "这是 Docker CLI 文档正文")

    # 组合结果
    if translated_frontmatter:
        result = f"---\n{translated_frontmatter}\n---\n\n{translated_body}"
    else:
        result = translated_body

    # 创建目标目录
    os.makedirs(os.path.dirname(target_file), exist_ok=True)

    # 写入目标文件
    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(result)

    print(f"完成: {target_file}")


def main():
    """主函数"""
    print("开始翻译 Docker CLI 文档 (第 201-250 个文件)...")
    print(f"总共 {len(FILES_TO_TRANSLATE)} 个文件\n")

    success_count = 0
    error_count = 0

    for i, relative_path in enumerate(FILES_TO_TRANSLATE, 1):
        source_file = os.path.join(SOURCE_BASE, relative_path)
        target_file = os.path.join(TARGET_BASE, relative_path)

        try:
            if not os.path.exists(source_file):
                print(f"[{i}/{len(FILES_TO_TRANSLATE)}] 源文件不存在: {source_file}")
                error_count += 1
                continue

            translate_file(source_file, target_file)
            success_count += 1
            print(f"[{i}/{len(FILES_TO_TRANSLATE)}] 进度: {success_count} 成功, {error_count} 失败\n")

        except Exception as e:
            print(f"[{i}/{len(FILES_TO_TRANSLATE)}] 错误: {relative_path}")
            print(f"错误信息: {e}\n")
            error_count += 1

    print("\n" + "="*60)
    print("翻译完成!")
    print(f"成功: {success_count} 个文件")
    print(f"失败: {error_count} 个文件")
    print("="*60)


if __name__ == "__main__":
    main()
