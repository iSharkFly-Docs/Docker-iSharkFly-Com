#!/usr/bin/env python3
"""
批量翻译 Docker CLI 文档的辅助脚本
此脚本不执行翻译，而是生成需要翻译的文件清单
"""

import os
from pathlib import Path

SOURCE_DIR = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/reference/cli/docker"
TARGET_DIR = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/reference/cli/docker"

def main():
    """生成翻译任务清单"""
    source_base = Path(SOURCE_DIR)
    target_base = Path(TARGET_DIR)

    # 获取所有 .md 文件并排序
    all_files = sorted(source_base.rglob("*.md"))
    files_to_translate = all_files[:50]

    print(f"共找到 {len(all_files)} 个 .md 文件")
    print(f"需要翻译前 50 个文件\n")
    print("=" * 100)

    for i, source_file in enumerate(files_to_translate, 1):
        rel_path = source_file.relative_to(source_base)
        target_file = target_base / rel_path

        # 检查文件是否已存在
        status = "✓ 已存在" if target_file.exists() else "待翻译"

        print(f"{i:2d}. [{status}] {rel_path}")

        # 确保目标目录存在
        target_file.parent.mkdir(parents=True, exist_ok=True)

    print("=" * 100)

    # 统计
    existing = sum(1 for f in files_to_translate if (target_base / f.relative_to(source_base)).exists())
    remaining = 50 - existing

    print(f"\n统计：")
    print(f"- 已翻译：{existing} 个文件")
    print(f"- 待翻译：{remaining} 个文件")
    print(f"- 总计：50 个文件")

    # 生成待翻译文件列表
    if remaining > 0:
        print(f"\n待翻译文件列表：")
        for source_file in files_to_translate:
            rel_path = source_file.relative_to(source_base)
            target_file = target_base / rel_path
            if not target_file.exists():
                print(f"  {source_file}")

if __name__ == "__main__":
    main()
