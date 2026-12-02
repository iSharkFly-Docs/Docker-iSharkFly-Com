#!/usr/bin/env python3
"""
翻译 Docker CLI 文档文件 151-200
"""

import os
import re
from anthropic import Anthropic

# 初始化 Anthropic 客户端
client = Anthropic()

# 文件列表（151-200）
FILES = [
    "dhi/attestation/get.md",
    "dhi/attestation/index.md",
    "dhi/attestation/list.md",
    "dhi/attestation/sbom.md",
    "dhi/auth/apk.md",
    "dhi/auth/deb.md",
    "dhi/auth/index.md",
    "dhi/catalog/get.md",
    "dhi/catalog/index.md",
    "dhi/catalog/list.md",
    "dhi/customization/build/get.md",
    "dhi/customization/build/index.md",
    "dhi/customization/build/list.md",
    "dhi/customization/build/logs.md",
    "dhi/customization/create.md",
    "dhi/customization/delete.md",
    "dhi/customization/edit.md",
    "dhi/customization/get.md",
    "dhi/customization/index.md",
    "dhi/customization/list.md",
    "dhi/customization/prepare.md",
    "dhi/index.md",
    "dhi/mirror/index.md",
    "dhi/mirror/list.md",
    "dhi/mirror/start.md",
    "dhi/mirror/stop.md",
    "image/build.md",
    "image/history.md",
    "image/import.md",
    "image/index.md",
    "image/inspect.md",
    "image/load.md",
    "image/ls.md",
    "image/prune.md",
    "image/pull.md",
    "image/push.md",
    "image/rm.md",
    "image/save.md",
    "image/tag.md",
    "index.md",
    "init.md",
    "inspect.md",
    "login.md",
    "logout.md",
    "manifest/annotate.md",
    "manifest/create.md",
    "manifest/index.md",
    "manifest/inspect.md",
    "manifest/push.md",
    "manifest/rm.md",
]

BASE_SRC = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/reference/cli/docker"
BASE_TARGET = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/reference/cli/docker"

def translate_content(content: str, filename: str) -> str:
    """使用 Claude API 翻译内容"""

    prompt = f"""你是一个专业的 Docker 文档翻译专家。请将以下英文 Markdown 文档翻译成中文。

翻译要求：
1. 保留 frontmatter（YAML 头部的 --- 之间的内容），翻译其中的 title 和 description 字段
2. 保留所有 Markdown 格式、代码块、链接结构
3. 保留所有链接路径不变
4. 使用专业的技术术语中文翻译
5. 确保翻译流畅自然
6. 代码块、命令行示例、API 端点等技术内容保持英文
7. 保留所有 HTML 标签和属性

文件名：{filename}

请直接返回翻译后的完整文档内容，不要添加任何解释。

原文档内容：

{content}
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

def process_file(relative_path: str) -> bool:
    """处理单个文件的翻译"""

    src_file = os.path.join(BASE_SRC, relative_path)
    target_file = os.path.join(BASE_TARGET, relative_path)

    # 检查源文件是否存在
    if not os.path.exists(src_file):
        print(f"❌ 源文件不存在: {src_file}")
        return False

    # 检查目标文件是否已存在
    if os.path.exists(target_file):
        print(f"⏭️  跳过已存在的文件: {relative_path}")
        return True

    print(f"📝 正在翻译: {relative_path}")

    # 读取源文件
    try:
        with open(src_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"❌ 读取文件失败 {src_file}: {e}")
        return False

    # 翻译内容
    translated = translate_content(content, relative_path)

    if translated is None:
        print(f"❌ 翻译失败: {relative_path}")
        return False

    # 确保目标目录存在
    target_dir = os.path.dirname(target_file)
    os.makedirs(target_dir, exist_ok=True)

    # 写入翻译后的文件
    try:
        with open(target_file, 'w', encoding='utf-8') as f:
            f.write(translated)
        print(f"✅ 翻译完成: {relative_path}")
        return True
    except Exception as e:
        print(f"❌ 写入文件失败 {target_file}: {e}")
        return False

def main():
    """主函数"""

    print(f"开始翻译文件 151-200（共 {len(FILES)} 个文件）\n")

    success_count = 0
    fail_count = 0
    skip_count = 0

    for i, file_path in enumerate(FILES, start=151):
        print(f"\n[{i}/200] ", end="")

        # 检查是否已存在
        target_file = os.path.join(BASE_TARGET, file_path)
        if os.path.exists(target_file):
            print(f"⏭️  跳过已存在: {file_path}")
            skip_count += 1
            continue

        result = process_file(file_path)

        if result:
            success_count += 1
        else:
            fail_count += 1

    print(f"\n\n{'='*60}")
    print(f"翻译完成！")
    print(f"成功: {success_count} 个")
    print(f"跳过: {skip_count} 个")
    print(f"失败: {fail_count} 个")
    print(f"总计: {len(FILES)} 个")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
