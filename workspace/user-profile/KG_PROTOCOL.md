# 知识图谱层协议 KG Protocol

## 概念

KG 层 = entities.json + relations.json，构建在 LanceDB 向量记忆之上的实体关系层。

**为什么不用 LanceDB 表？**
memory-lancedb-pro 插件目前只有 memories 表，不支持 entities/relations。
KG 层以 JSON 文件实现，等插件支持时可以迁移。

---

## 实体类型

| type | 说明 | 示例 |
|------|------|------|
| `person` | 真实人物 | 周涛、朋友 |
| `agent` | AI agent | huangzi、mangseng |
| `ai_model` | AI 模型 | MiniMax-M2.7 |
| `project` | 项目 | 小红书内容矩阵 |
| `tool` | 工具/系统 | infsh-cli、OpenClaw |
| `concept` | 抽象概念 | 极简科技风 |
| `system_component` | 系统组件 | memory-lancedb-pro |

---

## 关系类型

| type | 说明 | 示例 |
|------|------|------|
| `owns` | 拥有 | 周涛 → owns → main agent |
| `uses` | 使用 | 周涛 → uses → MiniMax-M2.7 |
| `participates_in` | 参与 | 周涛 → participates_in → 项目X |
| `knows` | 认识 | 周涛 → knows → 张三 |
| `manages_profile_for` | 管理档案 | timo → manages_profile_for → 周涛 |
| `serves` | 服务于 | xueqiu → serves → 周涛 |
| `part_of` | 属于 | huangzi → part_of → OpenClaw系统 |

---

## 什么时候提取实体

**触发条件（满足任一）：**
- 用户提到新人名/地名/工具名
- 用户开始/结束一个项目
- 用户提到自己和某人/某事物的关系
- agent 发现用户纠正了之前的认知

---

## 什么时候提取关系

**触发条件：**
- 用户明确说"我用 X"、"我和 Y 合作"、"Z 是我的工具"
- agent 从对话中推断出新的连接（要有具体依据）

---

## 操作规范

### 添加实体

```json
{
  "id": "entity_<type>_<name>",
  "name": "<显示名>",
  "type": "<类型>",
  "aliases": ["别名"],
  "description": "<一句话描述>",
  "first_seen": "<YYYY-MM-DD>",
  "last_updated": "<YYYY-MM-DD>"
}
```

### 添加关系

```json
{
  "id": "rel_<from>_<type>_<to>",
  "from": "<entity_id>",
  "to": "<entity_id>",
  "type": "<关系类型>",
  "strength": 0.8,
  "valid_from": "<YYYY-MM-DD>"
}
```

### 更新实体
- 改 `name`/`description`/`aliases` 时同步更新 `last_updated`
- 不删除实体，只在 relations 里让关系失效（`valid_to`）

### 更新关系
- 不删除关系，设置 `valid_to` 标记失效日期
- 同一 entity pair 可有多条关系（strength 不同）

---

## KG Recall 查询流程

当 agent 需要回答涉及"谁/什么/和谁有关"的问题时：

**Step 1 — 读取 entities.json**
找到 query 中涉及的实体 ID

**Step 2 — 读取 relations.json**
沿实体 ID 找所有出边/入边关系

**Step 3 — 扩展一跳**
沿关系找到第二层实体

**Step 4 — 结合 LanceDB**
把 KG 路径作为 context，连同 memory_recall 结果一起给 LLM

---

## 文件路径

```
~/.openclaw/workspace/user-profile/
├── entities.json   ← 实体库
├── relations.json ← 关系库
├── KG_PROTOCOL.md ← 本文件
```

---

## 示例场景

**用户说：** "我开始做小红书内容矩阵了"

Agent 应该：
1. 在 `entities.json` 添加项目实体：
   ```json
   {
     "id": "project_xiaohongshu",
     "name": "小红书内容矩阵",
     "type": "project",
     "description": "周涛的小红书内容运营项目",
     "first_seen": "2026-03-28",
     "last_updated": "2026-03-28"
   }
   ```
2. 在 `relations.json` 添加关系：
   ```json
   {
     "id": "rel_zhou_participates_xiaohongshu",
     "from": "zhoU",
     "to": "project_xiaohongshu",
     "type": "participates_in",
     "strength": 1.0,
     "valid_from": "2026-03-28"
   }
   ```
3. 更新 `profile.json` 的 `dynamic.current_projects`
