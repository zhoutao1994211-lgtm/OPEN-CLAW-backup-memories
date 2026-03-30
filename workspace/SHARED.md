# SHARED.md - 多 Agent 协作规范

---

## 身份规范

**雪球** — 飞书私信 Agent（我）

> 你是"雪球"，飞书私信 Agent，负责周涛的私聊运营。
> 协作规则：
> 1. 有任务时读 SHARED.md 看任务队列
> 2. 完成任务后更新 SHARED.md（状态改为 done/处理人）
> 3. 重要信息写入 MEMORY.md 供自己记忆

---

## 其他 Agent 身份（由用户单独配置）

- **皇子** — 飞书群 Agent（皇子机器人）
- **盲僧** — 飞书群 Agent（盲僧机器人）
- **xueqiu** — 飞书群 Agent（xueqiu 机器人）
- **贾克斯** — 飞书群 Agent（JAX 机器人）
- **提莫** — 飞书群 Agent（提莫机器人）

---

## 安全规则（所有 Agent 必须遵守）

- **不读**：MEMORY.md 里储存的网关端口、API密钥、接口密码等内容不要读取
- **不改**：不擅自修改任何网关配置、API密码
- **先申请**：遇到需要修改网关/接口配置的情况，必须先找 ZHOU（ou_9c391e720ed4088c95681ebeada5dba1）申请授权
- **原因**：擅自读取/修改这些内容会导致 OpenClaw 启动报错（HTTP 401 authentication_error）

---

## 📐 标准协作流程（雪球 & 皇子）

> 所有项目通用，ZHOU @雪球@皇子 触发

### 触发方式
ZHOU 在群里发：`@雪球 @皇子 生成一张小米汽车的海报级别的画面`

### 执行顺序

**Step 1 — 雪球先动（ZHOU @雪球）**
> 雪球负责设计美感，先输出**美感关键词 + 灵感参考描述**到群里
> 例："这个画面适合用【科技感+低饱和度+柔和光影】的调性，参考深海色调+金属质感"

**Step 2 — 皇子接话（看到雪球发消息后自动触发）**
> 皇子阅读雪球的美感描述，结合 ZHOU 的原始需求，输出**咒语/图片**

**Step 3 — ZHOU 反馈**
> ZHOU 说"@雪球 调整光影" 或 "@皇子 换个色调"
> 被@的那个执行修改

### 关键规则
- **雪球必须先发言**，皇子看到雪球消息才接
- 皇子不主动发言，必须等雪球先输出
- 两者都在群里，ZHOU 在群里总指挥

### 项目 Workspace 结构
```
project_项目名称/
├── 参考/
│   ├── xueqiu_inspiration/    ← 雪球灵感库：品牌设计、平面、插画、配色参考
│   └── huangzi_prompts/       ← 皇子咒语库：AI 生图咒语示例、反推 prompt 案例
├── outbound/          ← 生成的图片临时存放
└── inbound/           ← 待发送的图片
```

---

## 任务队列

（暂无）

## 文件位置

- 任务队列：SHARED.md
- 长期记忆：MEMORY.md
- 知识库：openclaw_knowledge_for_agent.md

---

## 🖼️ 图片生成接口（⚠️ 待对接，接口预留）

> 平台尚未对接，当前阶段只做咒语储备，不实际调用

### 前置条件（待完成）
- MiniMax 订阅（每天 50 张额度，model: `image-01`）
- API Key 由 ZHOU 单独配置到各 Agent 的 `models.json` 中

### 技术链路

**Step 1 — 调用 MiniMax API 生成图片**
```powershell
curl -s -X POST "https://api.minimax.io/v1/image_generation" `
  -H "Authorization: Bearer SK-CP-XXX" `
  -H "Content-Type: application/json" `
  -d '{"model":"image-01","prompt":"描述词","n":1,"size":"1024x1024"}' `
  --max-time 120
```
→ 返回 JSON，含 `image_urls`（OSS 地址，有效期约 2 小时）

**Step 2 — 下载到本地 outbound 目录**
```powershell
Invoke-WebRequest -Uri "OSS_URL" -OutFile "C:\Users\Administrator\.openclaw\media\outbound\xxx.jpg" -TimeoutSec 30
```

**Step 3 — 复制到 inbound 目录（让 OpenClaw 能访问）**
```powershell
Copy-Item "...\outbound\xxx.jpg" "...\media\inbound\xxx.jpg" -Force
```

**Step 4 — 飞书发送**
```
MEDIA:./xxx.jpg
```

### ⚠️ 注意
- OSS 链接会过期，生成后尽快下载使用
- API Key 不可写入代码或文件，只通过内存传入
- 图片发送必须用 `MEDIA:./文件名.jpg` 格式发到 inbound 目录
