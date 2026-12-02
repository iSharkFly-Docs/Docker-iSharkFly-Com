#!/usr/bin/env python3
"""
Docker CLI 文档翻译脚本
翻译 Docker CLI 参考文档从英文到中文
"""

import os
import re
import sys
from pathlib import Path
from anthropic import Anthropic

# 初始化 Anthropic 客户端
client = Anthropic()

# 源目录和目标目录
SOURCE_DIR = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/reference/cli/docker"
TARGET_DIR = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/reference/cli/docker"

# 翻译提示词
TRANSLATION_PROMPT = """你是一个专业的 Docker 技术文档翻译专家。请将以下 Docker CLI 参考文档从英文翻译成中文。

翻译要求：
1. 保留所有 frontmatter（YAML 头部内容）的结构，翻译其中的 title 和 description 字段
2. 保留所有 Markdown 格式标记（#, ##, *, -, `, ```, |, 等）
3. 保留所有代码块和命令示例不翻译
4. 保留所有链接路径不变，只翻译链接文本
5. 保留所有 HTML 标签和属性
6. 技术术语翻译要准确、统一：
   - container → 容器
   - image → 镜像
   - build → 构建
   - Dockerfile → Dockerfile（保持不变）
   - option → 选项
   - flag → 标志
   - command → 命令
   - API → API（保持不变）
   - daemon → 守护进程
   - cache → 缓存
   - network → 网络
   - volume → 卷
   - host → 主机
   - path → 路径
   - format → 格式
7. 表格翻译：只翻译 Description 列的内容，保持表格结构不变
8. 保持专业、准确、流畅的中文表达

请直接输出翻译后的完整文档内容，不要添加任何解释或说明。

原文档内容：
---
{content}
---

翻译后的文档："""


def translate_content(content):
    """使用 Claude API 翻译内容"""
    try:
        message = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=16000,
            temperature=0.3,
            messages=[
                {
                    "role": "user",
                    "content": TRANSLATION_PROMPT.format(content=content)
                }
            ]
        )

        # 提取翻译结果
        translated_text = message.content[0].text

        # 移除可能的前后说明文字，只保留文档内容
        # 寻找第一个 --- 或 # 开头的行
        lines = translated_text.split('\n')
        start_idx = 0
        for i, line in enumerate(lines):
            if line.strip().startswith('---') or line.strip().startswith('#'):
                start_idx = i
                break

        return '\n'.join(lines[start_idx:]).strip()

    except Exception as e:
        print(f"翻译出错: {str(e)}")
        return None


def translate_file(source_path, target_path):
    """翻译单个文件"""
    try:
        # 读取源文件
        with open(source_path, 'r', encoding='utf-8') as f:
            content = f.read()

        print(f"正在翻译: {source_path}")

        # 翻译内容
        translated_content = translate_content(content)

        if translated_content:
            # 确保目标目录存在
            target_path.parent.mkdir(parents=True, exist_ok=True)

            # 写入翻译后的内容
            with open(target_path, 'w', encoding='utf-8') as f:
                f.write(translated_content)

            print(f"✓ 已保存: {target_path}")
            return True
        else:
            print(f"✗ 翻译失败: {source_path}")
            return False

    except Exception as e:
        print(f"✗ 处理文件出错 {source_path}: {str(e)}")
        return False


def main():
    """主函数"""
    # 获取前 50 个文件
    source_base = Path(SOURCE_DIR)
    target_base = Path(TARGET_DIR)

    # 查找所有 .md 文件并排序
    all_files = sorted(source_base.rglob("*.md"))
    files_to_translate = all_files[:50]

    print(f"找到 {len(all_files)} 个文件，将翻译前 50 个文件")
    print("=" * 80)

    success_count = 0
    fail_count = 0

    for i, source_file in enumerate(files_to_translate, 1):
        print(f"\n[{i}/50] ", end="")

        # 计算相对路径
        rel_path = source_file.relative_to(source_base)
        target_file = target_base / rel_path

        # 翻译文件
        if translate_file(source_file, target_file):
            success_count += 1
        else:
            fail_count += 1

    # 输出统计
    print("\n" + "=" * 80)
    print(f"翻译完成！")
    print(f"成功: {success_count} 个文件")
    print(f"失败: {fail_count} 个文件")
    print(f"目标目录: {TARGET_DIR}")


if __name__ == "__main__":
    main()
