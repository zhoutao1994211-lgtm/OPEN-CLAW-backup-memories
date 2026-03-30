# KG Recall — 知识图谱增强检索

## 问题

传统 RAG：向量相似度 top-k → 精度不够

```
用户问："我的 agent 里谁在帮我做小红书？"
向量搜索：返回一堆片段，不知道是谁
```

KG 增强后：先走关系路径，找到答案，再向量验证

```
Step 1:  KG路径
  周涛 → participates_in → 小红书内容矩阵
        → owns → xueqiu
        → serves → 周涛
  
  推理出：xueqiu 可能是负责小红书的 agent

Step 2: 向量验证
  memory_recall(query="xueqiu 小红书")
  确认 xueqiu 确实参与小红书相关工作

Step 3: 融合输出
  KG路径 + 向量片段 → LLM → 最终回答
```

---

## KG Recall 算法

```python
def kg_recall(query: str, kg_depth: int = 2) -> dict:
    """
    返回结构:
    {
        "kg_context": [...],   # KG路径文字
        "vector_context": [...], # LanceDB向量结果
        "merged_context": str  # 融合后的 context
    }
    """
    
    # Step 1: 从 query 中识别目标实体
    # 用 LLM 提取 query 里的实体名/关系词
    
    # Step 2: KG 路径扩展（最多 kg_depth 跳）
    paths = []
    for entity_id in identified_entities:
        paths.extend(expand_kg(entity_id, depth=kg_depth))
    
    # Step 3: 收集路径上所有实体的 description
    kg_context = "\n".join([
        f"• {e['name']}: {e['description']}"
        for e in path_entities
    ])
    
    # Step 4: 用 KG 上下文 + query 一起查 LanceDB
    combined_query = f"{kg_context}\n\n用户问题: {query}"
    vector_results = memory_recall(query=combined_query, limit=5)
    
    # Step 5: 融合（KG 路径权重 + 向量分数）
    merged = merge_results(kg_context, vector_results, kg_weight=0.4)
    
    return {
        "kg_context": kg_context,
        "vector_context": vector_results,
        "merged_context": merged,
        "paths": paths  # 供调试
    }
```

---

## 融合权重策略

```
final_score = 0.4 * kg_relevance + 0.6 * vector_score

kg_relevance 规则:
- 实体在 query 中直接命中 → 1.0
- 实体通过 1 跳关系连接到 query 实体 → 0.7
- 实体通过 2 跳关系连接到 query 实体 → 0.4
- 无 KG 路径 → 0（完全依赖向量）
```

---

## 使用场景

| 场景 | KG 能帮上忙的问题类型 |
|------|----------------------|
| 实体关系类 | "谁在帮我做 X？"、"我和 Y 是什么关系？" |
| 项目归属类 | "我有哪些项目在跑？"、"哪个 agent 负责 Z？" |
| 系统诊断类 | "为什么 agent X 响应慢？"（沿关系路径查配置） |
| 偏好追溯类 | "我什么时候说过要改风格？"（timeline + KG） |

---

## 触发条件

**KG Recall 自动触发**（不需要用户指定），当 query 命中以下关键词时：
- 人名/agent 名："xueqiu"、"timo"、"盲僧"
- 关系词："谁在"、"谁的"、"哪个 agent"
- 项目词："项目"、"在做"、"负责"

**普通 RAG fallback**：无 KG 命中时，退回纯向量搜索。

---

## 调用方式（Agent 用）

每个 agent 可以这样调用（通过 exec 工具跑 Python 脚本）：

```
/*
Agent prompt 里加一条 instruction:

当被问到涉及"谁/哪个/什么关系"的问题时，
先用 KG recall 工具（见 KG_RECALL.md）增强检索。
*/
```

---

## 实现状态

KG recall 目前是**纯协议文档**，落地需要：
1. 每个 agent 的 SOUL.md 加触发规则（今天可做）
2. 可选：写一个 Python 脚本封装 kg_recall()，通过 exec 调用

---

## 后续优化方向

- [ ] 当 memory-lancedb-pro 支持 entities 表时，把 entities.json 迁移进 LanceDB
- [ ] KG 路径扩展用向量化替代 JSON 遍历（图数据库方向）
- [ ] 支持"矛盾检测"：查 timeline 时自动发现新旧事实冲突
