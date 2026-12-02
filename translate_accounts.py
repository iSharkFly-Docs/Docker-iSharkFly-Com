#!/usr/bin/env python3
"""
批量翻译 Docker 文档的辅助脚本
"""
import os

# 需要翻译的文件映射
files_to_translate = {
    # manage 目录
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/accounts/organization/manage/deactivate-account.md": 
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/accounts/organization/manage/deactivate-account.md",
    
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/accounts/organization/manage/general-settings.md": 
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/accounts/organization/manage/general-settings.md",
    
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/accounts/organization/manage/manage-a-team.md": 
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/accounts/organization/manage/manage-a-team.md",
    
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/accounts/organization/manage/manage-licenses.md": 
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/accounts/organization/manage/manage-licenses.md",
    
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/accounts/organization/manage/manage-products.md": 
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/accounts/organization/manage/manage-products.md",
    
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/accounts/organization/manage/manage-seats.md": 
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/accounts/organization/manage/manage-seats.md",
    
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/accounts/organization/manage/members.md": 
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/accounts/organization/manage/members.md",
    
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/accounts/organization/manage/user-access.md": 
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/accounts/organization/manage/user-access.md",
    
    # setup 目录
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/accounts/organization/setup/index.md": 
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/accounts/organization/setup/index.md",
    
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/accounts/organization/setup/convert-account.md": 
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/accounts/organization/setup/convert-account.md",
    
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/accounts/organization/setup/onboard.md": 
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/accounts/organization/setup/onboard.md",
    
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/accounts/organization/setup/orgs.md": 
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/accounts/organization/setup/orgs.md",
    
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/src/accounts/organization/setup/rollout.md": 
    "/Users/yuchenghu/Documents/WorkDir/iSharkFly/iSharkFly-Docs/Docker-iSharkFly-Com/i18n/zh/accounts/organization/setup/rollout.md",
}

# 打印待翻译文件列表
print("待翻译文件列表:")
print("=" * 80)
for idx, (src, dst) in enumerate(files_to_translate.items(), 1):
    src_exists = "✓" if os.path.exists(src) else "✗"
    print(f"{idx}. {src_exists} {os.path.basename(src)}")
print("=" * 80)
print(f"总计: {len(files_to_translate)} 个文件")
