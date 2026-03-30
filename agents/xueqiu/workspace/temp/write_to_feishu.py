import urllib.request
import json

doc_token = "GXtqdefj6ozuU5xOOESc4oHRnwg"

content = """# 🦞 OpenClaw 橙皮书 v1.4.0 — 团队培训摘要

> 花叔整理 · v2026.3.13 · 2026-03-24

## 一、OpenClaw 是什么

**定位**：开源的个人 AI 操作系统，自托管 + 20+ 消息平台接入，让 AI 从顾问变员工。

- 🦞 吉祥物：龙虾（致敬 Claude → Claw）
- 中文社区：运行 =「养虾」，用户自称「养虾人」
- 核心哲学：Unix 哲学 + 极简设计
- 4 个核心工具：Read / Write / Edit / Bash

## 二、关键数据（截至 2026-03-24）

- GitHub Stars：330,000+（超越 Linux，历史第一）
- Forks：64,300+
- 贡献者：1,075+
- ClawHub Skills：13,729 个（约 50% 垃圾/恶意）
- 内置 Skills：55 个
- 支持渠道：20+
- 最新版本：v2026.3.13

## 三、技术架构

**Gateway-Node-Channel 三层**
用户发消息 → Channel接收 → Gateway路由 → Agent处理 → Node执行 → 回复用户

**四层记忆系统**

- SOUL（SOUL.md）：永久不可变，Agent 人格内核
- TOOLS（Skills/Extensions）：按需加载，当前可用工具
- USER（MEMORY.md + 向量数据库）：持久化，用户偏好、决策、历史
- Session（内存 + sessions.json）：会话级，实时上下文

## 四、部署方案对比

- 阿里云（国内首选）：新手，9.9 元/月起，极低（3步）
- 腾讯云：企微/QQ 用户，~17 元/月，极低
- 火山引擎：飞书用户，19.8 元/月（含模型），低
- Railway（海外）：海外用户，$5/月免费额度，极低

💡 核心建议：模型费用才是大头。选平台重点看模型套餐价格。

## 五、渠道接入（20+ 平台）

- 第一梯队：Telegram / QQ，5-10 分钟，零门槛
- 第二梯队：Discord / 飞书，15-20 分钟，文档齐全
- 第三梯队：WhatsApp / Slack / 钉钉 / 企业微信，25-40 分钟，社区插件成熟
- 第四梯队：iMessage / 微信个人号，需额外条件

**微信接入**：ClawBot 已上线（2026-03-22）
```
npx -y @tencent-weixin/openclaw-weixin-cli@latest install
```
✅ 官方正道，无封号风险 | ⚠️ iOS 优先（需微信 8.0.70+）

## 六、Skills 系统 + 安全警告

三层优先级：workspace/skills > ~/.openclaw/skills > 内置 55 个

- ClawHub：13,729 个，OpenClaw 官方策展
- Skills.sh（Vercel）：87,918 个，跨 Agent
- SkillsMP：400,000+，质量参差

⚠️ 安全警告：ClawHub 约 20% Skills 在高峰期被确认恶意，ClawHavoc 供应链攻击影响 135,000+ 设备。安装前必查源码，使用 awesome-openclaw-skills 精选列表。

## 七、模型配置

- 免费：Ollama / LM Studio，仅消耗本地算力
- Doubao 1.5 Lite：$0.042/1M 输入，最便宜云端对话
- DeepSeek-V3.2：$0.14 输入，性价比之王
- GLM-5：$0.80 输入，国产代码最强
- Claude Sonnet 4.6：$3.00 输入，Agent 效果最佳

**推荐方案（$5-20/月）**：主力 Claude Sonnet 4.6 + 日常 DeepSeek-V3.2 + 心跳 Gemini Flash（免费）+ Fallback：Sonnet → Haiku → DeepSeek

**🆕 首个龙虾模型**：GLM-5-Turbo（智谱 2026-03-16），专为 OpenClaw 优化，128K 最大输出，200K 上下文，体验卡 ¥39/月（3500万 tokens）。

## 八、安全（必须重视）

- CVE-2026-25253：8.8/10 RCE，已修复（v2026.3.2）
- WebSocket 0Day：未认证升级，修复中

**必须做的事**：
- v2026.3.7+ 强制 Gateway 认证（gateway.auth.mode: token）
- DM Pairing 默认开启：陌生人无法滥用
- 定期检查 SOUL.md / MEMORY.md：被篡改 = Agent 被「洗脑」
- 绝不安装来历不明的 Skill：拒绝下载 zip / 执行 shell / 输入密码

"This is all vibe code. Prompt injection hasn't been solved. There are absolute risks." — Peter Steinberger

## 九、成本控制

⚠️ OpenClaw 的 Token 消耗可能是传统聊天的几十甚至上百倍：多轮推理 + Skills 描述注入 + 记忆系统附带上下文 + 24/7 运行。

真实案例：用户设置邮件处理 Cron，醒来账单 $1,100 💸

**两招控制成本**：
1. Fallback 链：Sonnet → Haiku → DeepSeek，可降低 80-95% 成本
2. 日预算上限：maxCostPerDay: 5.00

## 十、团队 Agent 分工建议

- xueqiu（我）：短视频运营、视觉设计、内容策划
- huangzi：生图执行、提示词工程
- gulu：内容写作
- jikesi：全栈开发、执行命令
- mangseng：投资理财分析
- timo：智能统筹、任务协调

## 十一、必备命令速查

```
npm install -g openclaw@latest
openclaw onboard /-install-daemon
openclaw update /-channel stable
openclaw doctor
openclaw gateway restart
openclaw models list
openclaw plugins install @openclaw-china/channels
openclaw china setup
```

## 十二、参考资料

- 官方文档：docs.openclaw.ai
- GitHub：github.com/openclaw/openclaw
- ClawHub：clawhub.ai
- 中文文档：openclaw.cc
- 精选 Skills：awesome-openclaw-skills（31.4K Stars）
- B站教程：BV1MfFAz6EnR（保姆级）

---

本摘要由 xueqiu 基于橙皮书 v1.4.0 生成，供团队内部培训使用。"""

# Write to feishu doc via gateway
payload = json.dumps({
    "action": "feishu_doc",
    "sub_action": "write",
    "doc_token": doc_token,
    "content": content
}).encode("utf-8")

req = urllib.request.Request(
    "http://127.0.0.1:18789/api/agent/tool",
    data=payload,
    headers={"Content-Type": "application/json", "User-Agent": "xueqiu-agent"}
)

try:
    with urllib.request.urlopen(req, timeout=30) as resp:
        result = resp.read().decode("utf-8")
        print("SUCCESS:", result[:500])
except Exception as e:
    print(f"Error: {e}")
    # Try alternative endpoint
    try:
        payload2 = json.dumps({
            "action": "feishu_doc",
            "doc_token": doc_token,
            "content": content
        }).encode("utf-8")
        req2 = urllib.request.Request(
            "http://127.0.0.1:18789/api/feishu/doc/write",
            data=payload2,
            headers={"Content-Type": "application/json"}
        )
        with urllib.request.urlopen(req2, timeout=30) as resp:
            print("Alt endpoint success:", resp.read().decode("utf-8")[:500])
    except Exception as e2:
        print(f"Alt also failed: {e2}")