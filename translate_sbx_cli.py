#!/usr/bin/env python3
"""
Translate sbx CLI documentation from English to Chinese.
This script translates all .md files in the src/reference/cli/sbx/ directory
to the i18n/zh/reference/cli/sbx/ directory.
"""

import os
import re
from pathlib import Path
from anthropic import Anthropic

# Initialize Anthropic client
client = Anthropic()

# Directory paths
SRC_DIR = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/reference/cli/sbx"
TARGET_DIR = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/reference/cli/sbx"

# Translation prompt template
TRANSLATION_PROMPT = """你是一个专业的Docker技术文档翻译专家。请将以下英文Docker CLI文档翻译成中文。

翻译要求：
1. 保留 frontmatter（YAML 头部的 --- 包围部分），翻译其中的 title 和 description 字段
2. 保留所有 Markdown 格式、代码块、链接结构、表格格式
3. 保留所有链接路径不变
4. 使用专业的技术术语中文翻译：
   - sandbox → 沙箱
   - container → 容器
   - image → 镜像
   - volume → 卷
   - network → 网络
   - daemon → 守护进程
   - agent → 代理
   - workspace → 工作空间
   - template → 模板
   - policy → 策略
   - secret → 密钥
   - skill → 技能
   - kit → 工具包
   - host → 主机
   - cloud → 云
   - local → 本地
5. 命令、选项、代码示例保持英文不变
6. 确保翻译流畅自然，符合中文技术文档习惯

原文：

{content}

请直接输出翻译后的完整内容，不要添加任何解释或说明。"""


def translate_text(content: str, file_path: str) -> str:
    """
    Translate English content to Chinese using Claude API.

    Args:
        content: English content to translate
        file_path: Path to the file being translated (for context)

    Returns:
        Translated Chinese content
    """
    try:
        message = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=16000,
            messages=[
                {
                    "role": "user",
                    "content": TRANSLATION_PROMPT.format(content=content)
                }
            ]
        )

        return message.content[0].text
    except Exception as e:
        print(f"Error translating {file_path}: {e}")
        return None


def process_file(src_file: Path, target_file: Path) -> bool:
    """
    Process a single file: read, translate, and write.

    Args:
        src_file: Source file path
        target_file: Target file path

    Returns:
        True if successful, False otherwise
    """
    try:
        # Read source file
        with open(src_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Skip if file is empty
        if not content.strip():
            print(f"Skipping empty file: {src_file}")
            return True

        print(f"Translating: {src_file.relative_to(SRC_DIR)}")

        # Translate content
        translated = translate_text(content, str(src_file))

        if translated is None:
            return False

        # Create target directory if needed
        target_file.parent.mkdir(parents=True, exist_ok=True)

        # Write translated content
        with open(target_file, 'w', encoding='utf-8') as f:
            f.write(translated)

        print(f"✓ Completed: {target_file.relative_to(TARGET_DIR)}")
        return True

    except Exception as e:
        print(f"Error processing {src_file}: {e}")
        return False


def main():
    """Main function to process all files."""
    src_path = Path(SRC_DIR)
    target_path = Path(TARGET_DIR)

    # Find all .md files
    md_files = sorted(src_path.rglob("*.md"))

    print(f"Found {len(md_files)} files to translate")
    print("=" * 60)

    success_count = 0
    fail_count = 0

    for src_file in md_files:
        # Calculate relative path and target file path
        rel_path = src_file.relative_to(src_path)
        target_file = target_path / rel_path

        if process_file(src_file, target_file):
            success_count += 1
        else:
            fail_count += 1

        print()

    print("=" * 60)
    print(f"Translation complete!")
    print(f"Success: {success_count}")
    print(f"Failed: {fail_count}")
    print(f"Total: {len(md_files)}")


if __name__ == "__main__":
    main()
