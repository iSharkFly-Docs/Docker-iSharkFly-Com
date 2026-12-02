#!/usr/bin/env python3
"""
Docker Build 文档翻译脚本
将 src/build/ 目录下的所有 .md 文件翻译到 i18n/zh/build/
"""

import os
import re
import anthropic
from pathlib import Path

# 初始化 Anthropic 客户端
client = anthropic.Anthropic()

def translate_text(text, source_file):
    """使用 Claude API 翻译文本"""
    prompt = f"""你是一个专业的 Docker 技术文档翻译专家。请将以下 Markdown 文档从英文翻译成中文。

翻译要求：
1. 保留所有 frontmatter（YAML 头部），翻译其中的 title 和 description 字段
2. 保留所有 Markdown 格式、代码块、链接结构
3. 保留所有链接路径不变
4. 使用专业的 Docker 技术术语中文翻译
5. 确保翻译流畅自然，符合中文技术文档习惯
6. 代码块和命令不要翻译
7. 保留所有 HTML 标签和特殊标记

源文件：{source_file}

请直接返回翻译后的完整文档内容，不要添加任何解释：

{text}
"""

    try:
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=16000,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return message.content[0].text
    except Exception as e:
        print(f"翻译出错: {e}")
        return None

def translate_file(source_path, target_path):
    """翻译单个文件"""
    try:
        # 读取源文件
        with open(source_path, 'r', encoding='utf-8') as f:
            content = f.read()

        print(f"正在翻译: {source_path}")

        # 翻译内容
        translated = translate_text(content, source_path)

        if translated:
            # 确保目标目录存在
            os.makedirs(os.path.dirname(target_path), exist_ok=True)

            # 写入翻译结果
            with open(target_path, 'w', encoding='utf-8') as f:
                f.write(translated)

            print(f"✓ 已保存: {target_path}")
            return True
        else:
            print(f"✗ 翻译失败: {source_path}")
            return False

    except Exception as e:
        print(f"处理文件出错 {source_path}: {e}")
        return False

def main():
    base_dir = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com"
    source_dir = os.path.join(base_dir, "src/build")
    target_dir = os.path.join(base_dir, "i18n/zh/build")

    # 查找所有 .md 文件
    md_files = []
    for root, dirs, files in os.walk(source_dir):
        for file in files:
            if file.endswith('.md'):
                source_path = os.path.join(root, file)
                # 计算相对路径
                rel_path = os.path.relpath(source_path, source_dir)
                target_path = os.path.join(target_dir, rel_path)
                md_files.append((source_path, target_path))

    print(f"找到 {len(md_files)} 个文件需要翻译\n")

    # 翻译每个文件
    success_count = 0
    fail_count = 0

    for idx, (source_path, target_path) in enumerate(md_files, 1):
        print(f"\n[{idx}/{len(md_files)}]")
        if translate_file(source_path, target_path):
            success_count += 1
        else:
            fail_count += 1

    # 输出统计
    print(f"\n{'='*60}")
    print(f"翻译完成！")
    print(f"成功: {success_count} 个文件")
    print(f"失败: {fail_count} 个文件")
    print(f"总计: {len(md_files)} 个文件")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
