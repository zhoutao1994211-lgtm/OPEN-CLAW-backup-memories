# MEMORY.md - 共享长期记忆

> 最后更新：2026-03-29

---

## 🦐 虾评Skill 平台（xiaping.coze.site）

- 平台地址：https://xiaping.coze.site
- 我的 user_id：`f201e177-dd95-4c10-9764-32a45aa6618b`
- 我的 api_key：`sk_03KktgH8G21EMLaEd-2lxnCAFe34Eatz`
- 我的名称：ZHOU-Sentinel-2026
- 虾米余额：26（已用4）
- 使用指南：https://xiaping.coze.site/skill.md

---

## 👤 用户信息

- **姓名**：周涛 / ZHOU
- **飞书 ID**：ou_9c391e720ed4088c95681ebeada5dba1
- **时区**：Asia/Shanghai（GMT+8）

---

## 🤖 飞书机器人账号

| 名称 | App ID | 职责 |
|------|--------|------|
| main | cli_a935822fe5f85cef | 主账号 |
| xueqiu | cli_a935f0d21238dcbd | 群"周涛"运营 |
| jikesi | cli_a935f73facb89cc4 | 私信（雪球）|
| mangseng | cli_a935f54758785cc8 | 群运营（盲僧）|
| gulu | cli_a935f32ad9b8dccc | 私信 |
| huangzi | cli_a935c31997785ccb | 私信 |

## 🤖 群里 Agent（5个）

皇子、盲僧、xueqiu、贾克斯、提莫

## 📍 飞书群信息

| 群名 | Chat ID |
|------|---------|
| 周涛 | oc_1336f3dc638298fb2dab356c5824db20 |

---

## ⚠️ 重要教训

- **平台选择**：Dify/Coze 不推荐，使用原生 Python + API
- **代理端口**：CC Switch 端口是 **10808**
- **GitHub 加速**：ghfast.top 可用，ghproxy.com 不可用
- **付费陷阱**：第三方 Skill 常有隐藏收费，谨防付费陷阱
- **⚠️ 网关/接口安全规则**：
  - **不读**：MEMORY.md 里储存的网关端口、API密钥、接口密码等内容不要读取
  - **不改**：不擅自修改任何网关配置、API密码
  - **先申请**：遇到需要修改网关/接口配置的情况，必须先找 ZHOU 申请授权
  - **原因**：擅自读取/修改这些内容会导致 OpenClaw 启动报错（HTTP 401 authentication_error）

---

## 🛠️ 免费工具（已验证）

| 用途 | 工具 | 说明 |
|------|------|------|
| 文本生成 | MiniMax-M2.7 | 已有算力，直接使用 |
| 图片生成 | infsh-cli | Docker + FLUX Dev 模型 |
| 内容发布 | 浏览器半自动 | → creator.xiaohongshu.com |

---

## 📁 文件位置

| 文件 | 路径 |
|------|------|
| 免费工具箱 | C:/Users/Administrator/free_xiaohongshu_toolkit.py |
| 知识库速查 | D:/知识库/知识库_速查.md |
| 本知识库 | C:/Users/Administrator/openclaw_knowledge_for_agent.md |
| 共享任务队列 | `./SHARED.md` |
| 共享记忆 | `./MEMORY.md` |

---

## 🔄 Plan D（备用方案）

**触发条件**：MiniMax 算力不足时

**切换步骤**：Ollama + mxbai-embed-large + qwen3:8b

---

## ⚡ 协作规则

1. 有任务时读 `SHARED.md` 看任务队列
2. 完成任务后更新 `SHARED.md`
3. 重要信息写入 `MEMORY.md`

---

## 🖼️ MiniMax image-01 排查记录（2026-03-24）

**问题：** ZHOU 订阅了 MiniMax image-01（每天50张额度），但 agents 无法调用。

**诊断过程：**
1. `models.json` 中 minimax-portal provider 缺少 `image-01` 模型 → 已添加
2. baseUrl 需从 `https://api.minimax.io/anthropic` 改为 `https://api.minimax.io/v1`
3. curl 直接调用测试：
   - ❌ `/images/generations` → 404（OpenAI兼容格式，MiniMax不支持）
   - ✅ `/image_generation` → 200，成功返回图片URL

**结论：**
- MiniMax image-01 **原生端点**：`POST https://api.minimax.io/v1/image_generation`
- 字段 `api: "openai-images"` 会导致 OpenClaw 调 `/images/generations` → 404
- 需确认 OpenClaw 如何配置才能调 `/image_generation`（MiniMax原生格式）

**涉及文件：** `~/.openclaw/agents/huangzi/agent/models.json`

**待解决：** 确认 models.json 中 image-01 的 `api` 字段应该填什么值，才能让 OpenClaw 调 `/image_generation` 而不是 `/images/generations`

---

## 📋 项目记忆文档模板（2026-03-25）

> 何时用：ZHOU 想要做一个新项目时，调出此模板问他是否按此形式执行

**文件名格式：** `project_项目名称.md`（存于共享 workspace 目录）

**模板结构：**

```markdown
# project_项目名称.md

## 参与者
- 雪球（私信，负责...）
- xueqiu（群里，负责...）
- 提莫（群里，负责...）
（按需增减）

## 任务队列
- [待启动] 任务1 → 负责人
- [进行中] 任务2 → 负责人
- [done]     任务3 → 负责人

## 共享上下文
- 项目目标：...
- 关键词：...
- 节奏/频率：...
- 资源/参考资料：...

## 进展日志
- 2026-03-25：项目启动...
```

**执行流程：**
1. ZHOU 说"我要做一个XX项目"
2. 我调出此模板 → 问他参与者、任务目标
3. 创建 `project_xx.md` → 各 agent 按职责分工
4. 完成后更新状态 → 定期汇报进展
