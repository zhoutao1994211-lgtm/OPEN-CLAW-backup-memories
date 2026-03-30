# user-profile 维护协议

## 目录结构

```
~/.openclaw/workspace/user-profile/
├── profile.json     ← 用户画像（静态+动态+事实）
├── relations.json  ← 实体关系图谱
├── timeline.json   ← 事实演变时间线
└── PROFILE_PROTOCOL.md  ← 本文件
```

## 核心原则

**所有 agent 共享同一份 profile.json**（放在共享 workspace 下），每个 agent 都有责任在发现新事实时更新它。

---

## 什么时候更新 profile.json

**必须记录：**
- 用户明确说了自己的偏好、习惯、目标
- 用户纠正了某个之前的信息
- 用户开始/结束一个项目
- 用户提到重要的人、地点、工具

**示例触发：**
- "我下周要去北京" → 更新 `dynamic.current_location`
- "以后内容风格要更口语化" → 更新 `preferences.tone`
- "这个项目停了" → 更新 `dynamic.projects`，在 timeline 里加一条

---

## 更新规范

### 1. 添加 fact（最常见）

```json
{
  "id": "fact_YYYYMMDD_NNN",
  "content": "用户偏好极简科技风演示",
  "source": "xueqiu session 2026-03-28",
  "confidence": 0.9,
  "tags": ["preference", "presentation"],
  "valid_from": "2026-03-28"
}
```

### 2. 事实矛盾/更新（timeline）

如果新事实和旧事实矛盾：
- 在 `timeline.json` 里**追加**新条目，标记 valid_to
- 不要直接删除旧记录

```json
{
  "id": "tl_YYYYMMDD_NNN",
  "type": "correction",
  "fact_id": "fact_20260325_001",
  "old_content": "用户偏好中文回复",
  "new_content": "用户现在中英文混合使用",
  "reason": "用户明确表示切换语言习惯",
  "valid_from": "2026-03-28",
  "source": "huangzi session"
}
```

### 3. 更新 dynamic 字段

`dynamic` 里的字段覆盖即可（不保留历史）：
- `current_projects`（当前项目列表）
- `goals`（近期目标）
- `last_active`（自动更新）

---

## 更新流程

1. **检测**：在对话中发现可记录的事实
2. **写入**：用 `edit` 工具更新 `profile.json`
3. **确认**：回复里简要说明"已记录：xxx"

---

## 读取协议

- 启动时：读 `profile.json` 了解用户当前状态
- 不需要每次都全量读，重点读 `static` + `dynamic` + 最新几条 `facts`
- `timeline.json` 只在矛盾检测时读取

---

## timo（智控中心）额外职责

timo 是 profile 的主要维护者：
- 定期检查 facts 是否有过期的
- 发现矛盾时写入 timeline
- 定期输出用户画像摘要（每周一次）

---

## 与 KG Recall 的关系

**profile.json** 管理用户的**事实和偏好**（用户视角）。
**entities.json + relations.json** 管理**实体和关系**（系统视角）。
**KG_RECALL.md** 定义**知识图谱增强检索**的算法和触发规则。

当发现用户提到新事物时：
1. 更新 profile.json 的 facts（如果涉及用户偏好/事实）
2. 同时检查 entities.json，看是否需要添加实体
3. 同时检查 relations.json，看是否需要添加关系

三者保持一致，同步更新。

**KG Recall 触发时：** 用 entities.json + relations.json 扩展路径，结合 memory_recall 融合输出。

## 注意

- 所有 agent 的 workspace 里有独立的 MEMORY.md（个人记忆）
- profile.json 是**用户视角**的共享事实，不等于 agent 个人记忆
- 不要把 agent 私人工作日志写入 profile.json
