# OpenClaw 橙皮书 v1.4.0 — 团队培训摘要

> 来源：花叔整理 · v1.4.0 · 适用版本 v2026.3.13 · 2026-03-24

---

## 一、OpenClaw 是什么

**一句话定位**：开源的「个人 AI 操作系统」，自托管服务 器 + 20+ 消息平台接入，让 AI 从「顾问」变「员工」。

- **吉祥物**：龙虾（致敬 Claude → Claw）
- **中文社区**：运行 OpenClaw =「养虾」，用户自称「养虾人」
- **核心哲学**：Unix 哲学（Small Tools, 可组合，文本流）+ 极简设计（4 个核心工具：Read/Write/Edit/Bash）

---

## 二、关键数据快照（截至 2026-03-24）

| 指标 | 数据 |
|------|------|
| GitHub Stars | 330,000+（超越 Linux 成为历史第一） |
| Forks | 64,300+ |
| 贡献者 | 1,075+ |
| ClawHub Skills | 13,729 个（但约 50% 是垃圾/重复/恶意） |
| 内置 Skills | 55 个 |
| 支持渠道 | 20+（WhatsApp/Telegram/Discord/飞书/钉钉等） |
| 最新版本 | v2026.3.13（2026-03-14） |

---

## 三、技术架构

### Gateway-Node-Channel 三层架构

```
用户发消息 → Channel接收 → Gateway路由 → Agent处理 → Node执行 → 回复用户
```

- **Gateway**：中央控制平面（24/7 运行），默认 `ws://127.0.0.1:18789`
- **Node**：设备端执行节点（camera/screen recording/system.run）
- **Channel**：20+ 消息渠道接入层

### 四层记忆系统

| 层级 | 文件 | 生命周期 | 说明 |
|------|------|---------|------|
| SOUL | SOUL.md | 永久不可变 | Agent 人格内核 |
| TOOLS | Skills/Extensions | 按需加载 | 当前可用工具 |
| USER | MEMORY.md + 向量数据库 | 持久化 | 用户偏好、决策、历史 |
| Session | 内存 + sessions.json | 会话级 | 实时上下文，Token 耗尽时压缩 |

---

## 四、部署方案对比

| 方案 | 适合人群 | 价格 | 难度 |
|------|---------|------|------|
| 本地 npm | 开发者/Mac/Linux | 免费 | 低 |
| Docker | 容器化用户 | 免费 | 中 |
| 阿里云（国内首选） | 新手 | 9.9 元/月起 | 极低（3步） |
| 腾讯云 | 企微/QQ 用户 | ~17 元/月 | 极低 |
| 火山引擎 | 飞书用户 | 19.8 元/月（含模型） | 低 |
| Railway（海外） | 海外用户 | $5/月免费额度 | 极低 |

**核心建议**：模型费用才是大头（服务器成本已很低）。选平台重点看模型套餐价格。

---

## 五、渠道接入（20+ 平台）

### 国内平台优先级

| 梯队 | 平台 | 难度 | 说明 |
|------|------|------|------|
| 第一 | Telegram / QQ | 5-10 分钟 | 零门槛 |
| 第二 | Discord / 飞书 | 15-20 分钟 | 文档齐全 |
| 第三 | WhatsApp / Slack / 钉钉 / 企业微信 | 25-40 分钟 | 社区插件成熟 |
| 第四 | iMessage / 微信个人号 | 需额外条件 | 需 Mac 或官方插件 |

### 微信接入（重要更新）

2026 年 3 月 22 日，微信官方推出 **ClawBot 插件**（iLink 协议）：

```bash
npx -y @tencent-weixin/openclaw-weixin-cli@latest install
```

- **优势**：官方正道、无封号风险、稳定
- **限制**：iOS 优先（需微信 8.0.70+），安卓时间表待定

---

## 六、Skills 系统

### 三层优先 级

1. **最高**：`workspace/skills/`（项目级）
2. **中**：`~/.openclaw/skills/`（全局）
3. **最低**：55 个内置 Skills

### ClawHub 生态

| 平台 | 技能数量 | 说明 |
|------|---------|------|
| ClawHub | 13,729 | OpenClaw 官方策展 |
| Skills.sh（Vercel） | 87,918 | 跨 Agent（Claude Code/Copilot 等） |
| SkillsMP | 400,000+ | 社区爬取，质量参差 |

### 安全警告（重要）

- ClawHub **约 20% 的 Skills 在高峰期被确认恶意**
- ClawHavoc 供应链攻击：800+ 恶意 Skills，135,000+ 设备受影响
- **安装前必查源码**：`awesome-openclaw-skills`（31.4K Stars）提供精选列表

---

## 七、模型配置

### 价格排行（输入 $ / 1M tokens）

| 排名 | 模型 | 输入 | 输出 | 一句话 |
|------|------|------|------|--------|
| 免费 | Ollama / LM Studio | 免费 | 免费 | 仅消耗本地算力 |
| 1 | Doubao 1.5 Lite | $0.042 | — | 最便宜云端对话 |
| 2 | Qwen3 8B | $0.05 | $0.40 | 轻量低成本 |
| 3 | DeepSeek-V3.2 | $0.14 | $0.28 | 性价比之王 |
| 5 | Qwen 3.5 Plus | $0.40 | $1.20 | 平衡之选 |
| 8 | Kimi K2.5 | $0.60 | $3.00 | 中文旗舰 |
| 9 | GLM-5 | $0.80 | $2.56 | 国产代码最强 |
| 13 | Claude Sonnet 4.6 | $3.00 | $15.00 | Agent 效果最佳 |

### 推荐方案

**方案四（推荐）**：混合最优 $5-20/月
```
主力：Claude Sonnet 4.6
日常：DeepSeek-V3.2
心跳/Cron：Gemini Flash（免费）或本地 Ollama
Fallback：Sonnet → Haiku → DeepSeek
```

### 🆕 首个「龙虾模型」：GLM-5-Turbo

2026 年 3 月 16 日智谱发布，专为 OpenClaw 训练优化：
- 128K 最大输出 / 200K 上下文
- 支持工具调用、长链执行、持久任务
- 体验卡 ¥39/月（3500万 tokens）

---

## 八、安全（必须重视）

### 已知漏洞

| CVE | 评分 | 类型 | 状态 |
|-----|------|------|------|
| CVE-2026-25253 | 8.8/10 | RCE（WebSocket 绕过） | 已修复（v2026.3.2） |
| WebSocket 0Day | — | 未认证升级 | 已确认，修复中 |

### 重要安全措施

1. **v2026.3.7+ 强制要求 Gateway 认证**（`gateway.auth.mode: token`）
2. **DM Pairing 默认开启**：陌生人无法滥用你的 Agent
3. **定期检查 SOUL.md 和 MEMORY.md**：被篡改=Agent 被「洗脑」
4. **绝不安装来历不明的 Skill**：拒绝要求下载 zip/执行 shell/输入密码的 Skill

### 创始人坦诚

> "This is all vibe code. Prompt injection hasn't been solved. There are absolute risks."
> — Peter Steinberger

---

## 九、成本控制

### Token 消耗警告

OpenClaw 的 Token 消耗可能是传统聊天的 **几十甚至上百倍**，因为：
- 多轮推理（一个简单任务可能触发 5-10 次 API 调用）
- Skills 描述注入 system prompt
- 记忆系统每次附带上下文
- 24/7 运行 + Cron 定时任务

**真实案例**：用户设置邮件处理 Cron，醒来发现账单 $1,100。

### 两招控制成本

1. **Fallback 链**：`Sonnet → Haiku → DeepSeek` 可降低 80-95% 成本
2. **日预算上限**：

```json
{
  "agents": {
    "defaults": {
      "budget": {
        "maxTokensPerDay": 500000,
        "maxCostPerDay": 5.00
      }
    }
  }
}
```

---

## 十、团队 Agent 分工建议

| Agent | 核心职责 | 能力边界 |
|-------|---------|---------|
| **xueqiu（我）** | 短视频运营、视觉设计、内容策划 | 封面设计、选题、数据分析 |
| **huangzi** | 生图执行、提示词工程 | AI 图片生成 |
| **gulu** | 内容写作 | 脚本、文案 |
| **jikesi** | 全栈开发、执行命令 | 代码、系统操作 |
| **mangseng** | 投资理财分析 | 金融数据分析 |
| **timo** | 智能统筹、任务协调 | 任务分发、调度 |

---

## 十一、必备命令速查

```bash
# 安装
npm install -g openclaw@latest

# 初始化
openclaw onboard /-install-daemon

# 更新
openclaw update /-channel stable

# 诊断
openclaw doctor

# 启动 Gateway
openclaw gateway restart

# 查看模型
openclaw models list

# 安装中国 IM 插件
openclaw plugins install @openclaw-china/channels
openclaw china setup
```

---

## 十二、参考资料

| 资源 | 地址 |
|------|------|
| 官方文档 | docs.openclaw.ai |
| GitHub | github.com/openclaw/openclaw |
| ClawHub | clawhub.ai |
| 中文文档 | openclaw.cc |
| 精选 Skills | awesome-openclaw-skills（31.4K Stars） |
| B站教程 | BV1MfFAz6EnR（保姆级：微信/飞书/钉钉/QQ） |

---

*本摘要由 xueqiu 基于橙皮书 v1.4.0 生成，供团队内部培训使用。如需详细某个章节，请查阅原文档。*