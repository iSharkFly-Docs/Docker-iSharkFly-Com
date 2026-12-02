#!/usr/bin/env python3
"""
Translate Docker CLI documentation files 301-350 from English to Chinese
"""

import os
import re
from anthropic import Anthropic

# Initialize Claude client
client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# File list (301-350)
FILES = [
    "node/inspect.md",
    "node/ls.md",
    "node/promote.md",
    "node/ps.md",
    "node/rm.md",
    "node/update.md",
    "offload/create.md",
    "offload/diagnose.md",
    "offload/index.md",
    "offload/rm.md",
    "offload/start.md",
    "offload/status.md",
    "offload/stop.md",
    "offload/version.md",
    "pass/get.md",
    "pass/index.md",
    "pass/ls.md",
    "pass/plugins/1password/index.md",
    "pass/plugins/1password/purge.md",
    "pass/plugins/1password/setup.md",
    "pass/plugins/disable.md",
    "pass/plugins/enable.md",
    "pass/plugins/index.md",
    "pass/plugins/ls.md",
    "pass/rm.md",
    "pass/run.md",
    "pass/set.md",
    "plugin/create.md",
    "plugin/disable.md",
    "plugin/enable.md",
    "plugin/index.md",
    "plugin/inspect.md",
    "plugin/install.md",
    "plugin/ls.md",
    "plugin/push.md",
    "plugin/rm.md",
    "plugin/set.md",
    "plugin/upgrade.md",
    "scout/attestation/add.md",
    "scout/attestation/get.md",
    "scout/attestation/index.md",
    "scout/attestation/list.md",
    "scout/cache/df.md",
    "scout/cache/index.md",
    "scout/cache/prune.md",
    "scout/compare.md",
    "scout/config.md",
    "scout/cves.md",
    "scout/enroll.md",
    "scout/environment.md",
]

BASE_DIR = "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com"
SRC_DIR = f"{BASE_DIR}/src/reference/cli/docker"
TARGET_DIR = f"{BASE_DIR}/i18n/zh/reference/cli/docker"


def translate_content(content: str, filename: str) -> str:
    """Translate document content using Claude API"""

    prompt = f"""你是一个专业的 Docker 技术文档翻译专家。请将以下英文文档翻译成中文。

文件名: {filename}

翻译要求：
1. 保留 frontmatter（YAML 头部的 ---...--- 之间的内容），翻译其中的 title 和 description 字段
2. 保留所有 Markdown 格式、代码块、链接结构
3. 保留所有链接路径不变
4. 使用专业的技术术语中文翻译：
   - container → 容器
   - image → 镜像
   - volume → 卷
   - network → 网络
   - node → 节点
   - swarm → 集群
   - service → 服务
   - stack → 堆栈
   - plugin → 插件
   - secret → 密钥
   - config → 配置
   - manager → 管理节点
   - worker → 工作节点
   - orchestrator → 编排器
   - availability → 可用性
   - reachability → 可达性
   - attestation → 证明
   - scout → Scout（保留）
   - cache → 缓存
5. 命令、选项、代码示例保持英文不变
6. 确保翻译流畅、准确、专业

请直接返回翻译后的完整文档内容，不要添加任何解释或说明。

原文：

{content}
"""

    try:
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=8000,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return message.content[0].text
    except Exception as e:
        print(f"❌ Translation failed for {filename}: {e}")
        return None


def process_file(relative_path: str) -> bool:
    """Process a single file"""
    src_file = os.path.join(SRC_DIR, relative_path)
    target_file = os.path.join(TARGET_DIR, relative_path)

    # Create target directory
    os.makedirs(os.path.dirname(target_file), exist_ok=True)

    # Check if file exists
    if not os.path.exists(src_file):
        print(f"⚠️  Source file not found: {src_file}")
        return False

    # Check if already translated
    if os.path.exists(target_file):
        print(f"⏭️  Already translated: {relative_path}")
        return True

    # Read source content
    try:
        with open(src_file, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"❌ Failed to read {src_file}: {e}")
        return False

    # Translate
    print(f"🔄 Translating: {relative_path}...", end=' ', flush=True)
    translated = translate_content(content, relative_path)

    if translated is None:
        print("❌ FAILED")
        return False

    # Write translated content
    try:
        with open(target_file, 'w', encoding='utf-8') as f:
            f.write(translated)
        print("✅ DONE")
        return True
    except Exception as e:
        print(f"❌ Failed to write {target_file}: {e}")
        return False


def main():
    """Main function"""
    print("=" * 80)
    print("Docker CLI Documentation Translation: Files 301-350")
    print("=" * 80)
    print()

    success_count = 0
    failed_count = 0
    skipped_count = 0

    for i, file_path in enumerate(FILES, start=301):
        print(f"\n[{i}/350] ", end='')
        result = process_file(file_path)

        if result:
            if os.path.exists(os.path.join(TARGET_DIR, file_path)):
                # Check if it was already there
                success_count += 1
        else:
            failed_count += 1

    print()
    print("=" * 80)
    print("Translation Summary")
    print("=" * 80)
    print(f"✅ Successfully translated: {success_count}")
    print(f"❌ Failed: {failed_count}")
    print(f"📊 Total: {len(FILES)}")
    print()


if __name__ == "__main__":
    main()
