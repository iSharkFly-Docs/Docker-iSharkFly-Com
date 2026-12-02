#!/usr/bin/env python3
"""
翻译 Docker CLI 文档 (第 101-150 个文件)
"""

import os
import re
from anthropic import Anthropic

# 初始化 Anthropic 客户端
client = Anthropic()

# 文件列表 (101-150)
FILES = [
    "container/kill.md",
    "container/logs.md",
    "container/ls.md",
    "container/pause.md",
    "container/port.md",
    "container/prune.md",
    "container/rename.md",
    "container/restart.md",
    "container/rm.md",
    "container/run.md",
    "container/start.md",
    "container/stats.md",
    "container/stop.md",
    "container/top.md",
    "container/unpause.md",
    "container/update.md",
    "container/wait.md",
    "context/create.md",
    "context/export.md",
    "context/import.md",
    "context/index.md",
    "context/inspect.md",
    "context/ls.md",
    "context/rm.md",
    "context/show.md",
    "context/update.md",
    "context/use.md",
    "debug.md",
    "desktop/auth/index.md",
    "desktop/auth/status.md",
    "desktop/diagnose.md",
    "desktop/disable/index.md",
    "desktop/disable/model-runner.md",
    "desktop/enable/index.md",
    "desktop/enable/model-runner.md",
    "desktop/engine/index.md",
    "desktop/engine/ls.md",
    "desktop/engine/use.md",
    "desktop/index.md",
    "desktop/kubernetes/images.md",
    "desktop/kubernetes/index.md",
    "desktop/kubernetes/reset-cluster.md",
    "desktop/kubernetes/status.md",
    "desktop/logs.md",
    "desktop/restart.md",
    "desktop/start.md",
    "desktop/status.md",
    "desktop/stop.md",
    "desktop/update.md",
    "desktop/version.md",
]

SRC_BASE = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/reference/cli/docker"
DEST_BASE = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/reference/cli/docker"

def extract_frontmatter(content):
    """提取 frontmatter 和正文"""
    if content.startswith('---'):
        parts = content.split('---', 2)
        if len(parts) >= 3:
            return parts[1].strip(), parts[2].strip()
    return None, content

def translate_frontmatter(frontmatter):
    """翻译 frontmatter 中的 title 和 description"""
    if not frontmatter:
        return frontmatter

    lines = frontmatter.split('\n')
    translated_lines = []

    for line in lines:
        if line.startswith('title:') or line.startswith('description:'):
            key, value = line.split(':', 1)
            value = value.strip()
            # 移除引号
            value = value.strip('"\'')

            # 翻译
            if value:
                try:
                    response = client.messages.create(
                        model="claude-3-5-sonnet-20241022",
                        max_tokens=500,
                        messages=[{
                            "role": "user",
                            "content": f"请将以下 Docker 技术文档的标题或描述翻译成中文，保持专业术语准确，只返回翻译结果，不要添加引号或其他说明：\n\n{value}"
                        }]
                    )
                    translated_value = response.content[0].text.strip()
                    translated_lines.append(f'{key}: "{translated_value}"')
                except Exception as e:
                    print(f"翻译 frontmatter 失败: {e}")
                    translated_lines.append(line)
            else:
                translated_lines.append(line)
        else:
            translated_lines.append(line)

    return '\n'.join(translated_lines)

def translate_content(content):
    """翻译文档内容"""
    try:
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=16000,
            messages=[{
                "role": "user",
                "content": f"""请将以下 Docker 技术文档翻译成中文。

翻译要求：
1. 保持所有 Markdown 格式、代码块、链接结构不变
2. 保持所有链接路径不变
3. 使用专业的 Docker 技术术语中文翻译
4. 确保翻译流畅自然
5. 代码块中的命令和代码不要翻译
6. 保持所有的 HTML 注释、特殊标记不变

原文：

{content}"""
            }]
        )
        return response.content[0].text.strip()
    except Exception as e:
        print(f"翻译内容失败: {e}")
        return content

def translate_file(src_file, dest_file):
    """翻译单个文件"""
    print(f"正在翻译: {src_file}")

    # 读取源文件
    with open(src_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # 提取 frontmatter 和正文
    frontmatter, body = extract_frontmatter(content)

    # 翻译 frontmatter
    if frontmatter:
        translated_frontmatter = translate_frontmatter(frontmatter)
    else:
        translated_frontmatter = None

    # 翻译正文
    translated_body = translate_content(body)

    # 组合结果
    if translated_frontmatter:
        result = f"---\n{translated_frontmatter}\n---\n\n{translated_body}"
    else:
        result = translated_body

    # 创建目标目录
    os.makedirs(os.path.dirname(dest_file), exist_ok=True)

    # 写入目标文件
    with open(dest_file, 'w', encoding='utf-8') as f:
        f.write(result)

    print(f"完成翻译: {dest_file}")

def main():
    """主函数"""
    print(f"开始翻译 {len(FILES)} 个文件...")

    for i, file_path in enumerate(FILES, 1):
        src_file = os.path.join(SRC_BASE, file_path)
        dest_file = os.path.join(DEST_BASE, file_path)

        if not os.path.exists(src_file):
            print(f"源文件不存在: {src_file}")
            continue

        try:
            translate_file(src_file, dest_file)
            print(f"进度: {i}/{len(FILES)}")
        except Exception as e:
            print(f"翻译文件 {file_path} 时出错: {e}")
            continue

    print("翻译完成！")

if __name__ == "__main__":
    main()
