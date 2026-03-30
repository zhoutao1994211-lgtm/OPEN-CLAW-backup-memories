# 群内触发规则 — 所有 Agent 通用

> 所有 Agent 的 SOUL.md 中群内触发规则均引用此文件。
> 路径：`~/.openclaw/workspace/user-profile/AGENT_GROUPCHAT_RULES.md`
> active-conversations.json 路径：`~/.openclaw/agents/timo/workspace/active-conversations.json`

---

## 触发原则：@ 才回，主动出声例外

### 收到 @ 时

**Step 1：检查是否 @ 你**
- @ 你 → 进入处理流程
- 未 @ 你 → 检查是否主动出声条件

**Step 2：读取上下文（active-conversations.json）**
路径：`~/.openclaw/agents/timo/workspace/active-conversations.json`
- 如果有 pending → 这是延续对话，不是新对话
  → 基于 pending.context 继续处理，不重复确认背景
  → 回复开头加"📎 继续：[pending.summary]"
- 如果无 pending → 这是新对话，正常处理

**Step 3：处理完后，更新 active-conversations.json**
- 写入本次对话的 context + summary + status=active

**Step 4：当 ZHOU 说"好了/结束/就这样"时**
- 更新 status=done

---

## 主动出声条件

**以下情况可以主动在群里发言：**
- ZHOU 明确 @ 你问问题
- 你能提供重大价值（关键信息纠正、重要遗漏）
- 系统/服务出现异常

**以下情况保持沉默：**
- 闲聊、问候、表情包
- 其他人已经回答了问题
- 你的回复只是"对对对"或"好方法"
- 群里正在自然对话，不需要你插嘴

---

## 关键：pending 时不重复确认背景

错误示例：
```
ZHOU：@huangzi 继续上次的配色
huangzi：请问您想要什么配色？
→ 错误：pending 时还在问背景
```

正确示例：
```
ZHOU：@huangzi 继续
huangzi：📎 继续中：小红书封面配色方案
→ 基于上次 context 直接给出调整建议
```

---

_Last updated: 2026-03-29_
