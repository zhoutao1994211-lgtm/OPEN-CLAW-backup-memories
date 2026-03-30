# -*- coding: utf-8 -*-
import subprocess
import json

# Read file with UTF-8
with open(r'C:\Users\Administrator\.openclaw\agents\xueqiu\workspace\OpenClaw橙皮书摘要-团队培训版.md', 'r', encoding='utf-8') as f:
    content = f.read()

print(f"File length: {len(content)} chars")

# Try openclaw message command to see if there's a way to write docs
result = subprocess.run(
    ['openclaw.cmd', 'help'],
    capture_output=True, text=True, encoding='utf-8', errors='replace',
    timeout=15
)
print("Help output:", result.stdout[:500])
print("Help stderr:", result.stderr[:300])