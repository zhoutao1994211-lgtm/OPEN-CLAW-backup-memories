# HEARTBEAT.md - Gulu 定时任务

## GitHub 狩猎任务（每周二、四、六）

当我收到心跳检测时，执行以下任务：

```
1. 打开 GitHub trending 页面（https://github.com/trending）
2. 搜索过去24小时内的 Python 或 JavaScript 新项目
3. 关键词：xiaohongshu、social media、AI agent、CLI tool、automation
4. 发现有趣项目时：
   - 克隆到 ~/gulu-github-hunts/
   - 记录到 knowledge/github发现.md
   - 格式：## [日期] 项目名 | 链接 | 为什么有趣 | 潜在用途
5. 如果有新发现，通知 ZHOU
```

**GitHub 搜索示例**：
- `site:github.com xiaohongshu api` （小红书相关）
- `site:github.com "AI agent" python` （AI Agent 项目）
- `site:github.com trending` （今日热门）

---

## 代码巡检（每周一）

```
检查 ~/projects/ 目录下的项目：
- git status 有没有未提交的改动？
- 有没有报错日志需要处理？
- 有没有依赖更新可用？
```

---

## 使用说明

- **心跳触发**：每次飞书消息符合心跳规则时触发
- **执行频率**：GitHub 狩猎每天最多1次，避免过度消耗
- **静默规则**：晚上23:00-早上08:00不主动推送，除非紧急

---

> 心跳任务不需要回复 HEARTBEAT_OK，除非有具体发现要通知。
