# -*- coding: utf-8 -*-
import urllib.request
import json
import sys

doc_token = "GXtqdefj6ozuU5xOOESc4oHRnwg"

content = """# 🦞 OpenClaw 橙皮书 v1.4.0 — 团队培训摘要

> 花叔整理 · v2026.3.13 · 2026-03-24

## 一、OpenClaw 是什么

开源的个人 AI 操作系统，自托管 + 20+ 消息平台接入，让 AI 从顾问变员工。

- 🦞 吉祥物：龙虾
- 4 个核心工具：Read / Write / Edit / Bash

## 二、关键数据（截至 2026-03-24）

- GitHub Stars：330,000+（超越 Linux，历史第一）
- Forks：64,300+
- ClawHub Skills：13,729 个（约 50% 垃圾/恶意）
- 支持渠道：20+
- 最新版本：v2026.3.13

## 三、技术架构

Gateway-Node-Channel 三层 + 四层记忆系统（SOUL/TOOLS/USER/Session）

## 四、部署方案对比

阿里云（首选）：9.9 元/月起 | 腾讯云：~17 元/月 | 火山引擎：19.8 元/月

## 五、渠道接入

第一梯队：Telegram / QQ（5-10 分钟）| 第二梯队：Discord / 飞书（15-20 分钟）| 第三梯队：WhatsApp / 钉钉 / 企业微信（25-40 分钟）

微信 ClawBot：`npx -y @tencent-weixin/openclaw-weixin-cli@latest install`

## 六、Skills 系统 + 安全警告

⚠️ ClawHub 约 20% Skills 被确认恶意，ClawHavoc 影响 135,000+ 设备。安装前必查源码。

## 七、模型配置

推荐方案（$5-20/月）：主力 Claude Sonnet 4.6 + 日常 DeepSeek-V3.2 + 心跳 Gemini Flash 免费 + Fallback 链

🆕 GLM-5-Turbo（智谱）：首个龙虾模型，¥39/月体验卡

## 八、安全

CVE-2026-25253（8.8/10 RCE）已修复。必须做：Gateway 认证 + DM Pairing + 定期检查 SOUL.md/MEMORY.md

## 九、成本控制

⚠️ Token 消耗是传统聊天几十到上百倍。真实案例：账单 $1,100 💸

两招：Fallback 链（降 80-95% 成本）+ 日预算上限 maxCostPerDay: 5.00

## 十、团队 Agent 分工

- xueqiu：短视频运营、视觉设计
- huangzi：生图执行、提示词工程
- gulu：内容写作
- jikesi：全栈开发、执行命令
- mangseng：投资理财分析
- timo：智能统筹、任务协调

## 十一、必备命令

npm install -g openclaw@latest | openclaw onboard -install-daemon | openclaw doctor | openclaw gateway restart

## 十二、参考资料

docs.openclaw.ai | github.com/openclaw/openclaw | clawhub.ai | awesome-openclaw-skills

---

本摘要由 xueqiu 基于橙皮书 v1.4.0 生成，供团队内部培训使用。"""

print(f"Content length: {len(content)} chars")
print(f"Doc token: {doc_token}")

# Try OpenClaw gateway API endpoints
endpoints = [
    "http://127.0.0.1:18789/api/v1/feishu/doc/write",
    "http://127.0.0.1:18789/api/feishu/write",
    "http://127.0.0.1:18789/api/feishu/doc",
    "http://127.0.0.1:18789/api/tool/feishu_doc",
]

for ep in endpoints:
    try:
        payload = json.dumps({"action": "write", "doc_token": doc_token, "content": content}).encode("utf-8")
        req = urllib.request.Request(ep, data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            result = resp.read().decode("utf-8")
            print(f"SUCCESS {ep}:", result[:300])
            break
    except Exception as e:
        print(f"FAILED {ep}: {type(e).__name__}: {e}")
else:
    print("All endpoints failed.")
    print("Trying basic connectivity check...")
    try:
        req = urllib.request.Request("http://127.0.0.1:18789/", timeout=5)
        with urllib.request.urlopen(req) as resp:
            print("Gateway is reachable:", resp.status)
    except Exception as e:
        print("Gateway not reachable:", e)