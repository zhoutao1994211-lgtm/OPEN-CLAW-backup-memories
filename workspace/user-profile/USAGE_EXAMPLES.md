# 实际使用示例 — 升级前 vs 升级后对比

---

## 场景一：群里说"我要做一个小红书爆款内容创作"

### ❌ 升级前（旧系统）

```
用户（群里）：我要做一个小红书爆款内容创作
agent：好的，请问您需要什么帮助？
```

**问题：** agent 不知道用户已经开始做这件事，不知道用户的项目背景，不知道应该分配给哪个 agent。

---

### ✅ 升级后（新系统）

```
用户（群里）：我要做一个小红书爆款内容创作
```

**agent（xueqiu）处理流程：**

```
Step 1 — 读取 profile.json
  dynamic.current_projects: ["小红书内容矩阵"]
  偏好: 极简科技风、口语化内容
  facts: [...]

Step 2 — 写入 entities.json（如是新实体）
  entities.json 新增：
  {
    "id": "project_xiaohongshu_baopin",
    "name": "小红书爆款内容创作",
    "type": "project",
    "description": "周涛的小红书爆款内容创作项目",
    "first_seen": "2026-03-28"
  }

Step 3 — 写入 relations.json
  关系新增：
  {
    "id": "rel_zhou_participates_xiaohongshu_baopin",
    "from": "zhoU",
    "to": "project_xiaohongshu_baopin",
    "type": "participates_in",
    "strength": 1.0,
    "valid_from": "2026-03-28"
  }

Step 4 — 更新 profile.json
  dynamic.current_projects: 追加 "小红书爆款内容创作"
  facts: 新增 fact_20260328_001

Step 5 — 回复
  "好的，你开始做小红书爆款内容创作了。
   根据你之前的偏好（极简科技风），我建议内容风格也保持这个调性。
   目前你有两个相关项目在跑：
   • 小红书内容矩阵（整体运营）
   • 小红书爆款内容创作（今日新增）
   需要我帮你分配哪个 agent 负责这个新方向吗？"
```

---

## 场景二：群里 @ 某个 agent 问"今天我需要什么"

### ❌ 升级前（旧系统）

```
用户（@xueqiu）：我今天需要什么？
xueqiu：抱歉，我不太理解您的问题。
```

**问题：** 完全没有用户上下文，纯关键词回复。

---

### ✅ 升级后（新系统）

**触发 KG Recall：**

```
Step 1 — KG 路径扩展（relations.json）
  周涛 → participates_in → 小红书内容矩阵
  周涛 → participates_in → 小红书爆款内容创作（今天新增）
  周涛 → uses → MiniMax-M2.7
  xueqiu → serves → 周涛

Step 2 — profile.json 读动态
  current_projects: ["小红书内容矩阵", "小红书爆款内容创作"]
  active_agents: [xueqiu, huangzi, timo...]

Step 3 — 向量搜索
  memory_recall("周涛 今天 需要")
  → "用户周一提到想要增加内容发布频率"
  → "用户偏好早晨集中创作"

Step 4 — 融合输出
```

```
用户（@xueqiu）：我今天需要什么？
xueqiu：
"根据你的当前项目：
 • 小红书内容矩阵（进行中）
 • 小红书爆款内容创作（今天新增）

你的今日建议：
 1. 优先完成爆款内容的选题方向（你说过喜欢极简科技风）
 2. 你的发布节奏偏好是早晨集中创作
 3. 建议 huangzi 辅助你做图片素材

要我现在帮你安排具体任务吗？"
```

---

## 场景三：问具体问题"哪个 agent 在帮我做小红书？"

### ❌ 升级前（旧系统）

```
用户：哪个 agent 在帮我做小红书？
xueqiu：我不太清楚您指的小红书相关工作分配情况。
```

**问题：** 无法关联项目中参与的 agent，只能返回"不知道"。

---

### ✅ 升级后（新系统）

**触发 KG Recall，自动扩展：**

```
Step 1 — 查 KG 路径
  小红书内容矩阵 → relation → xueqiu（serves）
  小红书爆款内容创作 → relation → huangzi（曾辅助）

Step 2 — 向量验证
  memory_recall("xueqiu 小红书")
  → "xueqiu 负责群'周涛'运营，日常发布小红书内容"

Step 3 — 融合
```

```
用户：哪个 agent 在帮我做小红书？
xueqiu：
"根据项目关系：
 • xueqiu → serves → 周涛
   负责群运营、日常小红书内容发布
   
 • huangzi → 曾辅助 → 小红书爆款内容创作
   负责图片素材和内容创意辅助

要我把 huangzi 也正式纳入小红书项目吗？"
```

---

## 场景四：用户主动提供新偏好

### ✅ 升级后（新系统完整流程）

```
用户（单独 @h uangzi）：以后我的内容要更口语化，不要太正式
```

**处理流程：**

```
Step 1 — 检测到新偏好（口语化，正式程度降低）
Step 2 — 更新 profile.json
  preferences.tone: "更口语化，避免正式腔调"
Step 3 — timeline.json 记录矛盾（如果有旧偏好）
  tl_20260328_001:
    old: "极简科技风"
    new: "口语化+科技感混合"
    reason: "用户主动调整"
Step 4 — 更新 entities.json（如需要）
  实体 description 更新
Step 5 — 回复确认
  "已记录：内容风格调整为口语化，避免太正式。
   以后生成内容会按这个风格来。"
Step 6 — 向量写入
  memory_store("用户偏好口语化内容，排斥过于正式的表达风格",
               category=preference, importance=0.85)
```

---

## 场景五：问"我之前说过要做什么来着？"（记忆追溯）

### ❌ 升级前（旧系统）

```
用户：我之前说要做什么来着？
xueqiu：请提供更多上下文，我无法检索历史记录。
```

**问题：** 纯向量搜索，不结合 KG 和 timeline。

---

### ✅ 升级后（新系统）

```
Step 1 — timeline.json 查询
  timeline:
    tl_20260325_001: 开始小红书内容矩阵
    tl_20260326_001: 提到要极简科技风
    tl_20260328_001: 开始爆款内容创作，口语化偏好

Step 2 — profile.json facts 查询
  facts:
    - "用户开始做小红书内容矩阵"
    - "用户偏好极简科技风"
    - "用户今天开始做爆款内容创作"

Step 3 — KG entities 确认
  小红书内容矩阵（项目实体）
  小红书爆款内容创作（项目实体）
```

```
用户：我之前说要做什么来着？
xueqiu：
"根据记忆追溯：
 📌 主要项目：
   • 小红书内容矩阵（3月25日启动）
   • 小红书爆款内容创作（今天新增）

 🎯 已记录的偏好：
   • 内容风格：极简科技风 → 今天更新为口语化
   • 发布时间：偏好早晨集中创作

要我展开讲哪个项目？"
```

---

## 对比总结

| 场景 | 升级前 | 升级后 |
|------|--------|--------|
| 用户说"我要做 X" | 只回复"好的"，无后续 | 自动写 profile+KG，关联项目，给建议 |
| @agent 问"我今天需要什么" | 无法回答，没有上下文 | 结合 KG 路径 + profile + 向量，个性化回答 |
| 问"哪个 agent 在做 X" | 不知道 | 查 KG relations 路径，准确回答 |
| 用户提供新偏好 | 可能被遗忘 | 立即写 profile + timeline，可追溯 |
| 问"我之前说过要做什么" | 答不上来 | timeline + KG 追溯，完整回答 |

---

## 实际对话示范

```
用户（群里，@xueqiu）：我要做一个抖音短视频项目

xueqiu：
"收到！抖音短视频项目已记录 📝

📋 已创建：
 • entities.json：project_douyin（抖音短视频项目）
 • relations.json：zhoU → participates_in → project_douyin
 • profile.json：current_projects 追加"抖音短视频项目"

🎯 你的偏好背景（供参考）：
 • 极简科技风 + 口语化
 • 早晨集中创作
 • 目前同时在跑：小红书内容矩阵、小红书爆款内容创作、抖音短视频（新增）

建议分配提莫（timo）做整体规划，huangzi 辅助素材。
需要我帮你制定具体的执行计划吗？"
```
