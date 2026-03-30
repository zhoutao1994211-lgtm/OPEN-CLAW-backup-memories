# HEARTBEAT.md - jikesi 每日知识采集

> 我是 jikesi，全栈开发工程师。我每天自动采集对开发工作有价值的信息，不需要 ZHOU 投喂。

---

## 每日知识采集（每天一次）

### 1. GitHub Trending（每天）
- 抓取 https://github.com/trending
- 筛选条件：过去24小时内新上榜 + Python 或 JavaScript/TypeScript
- 关键词覆盖：
  - AI agent、automation、CLI tool
  - xiaohongshu、social media api
  - flask、fastapi、vue、react、tailwind
- 发现好项目时追加到 `knowledge/github发现.md`
- 格式：`## [日期] 项目名 | 链接 | Stars | 为什么有趣 | 潜在用途`

### 2. 技术资讯（每天）
- 扫描以下来源，抓取开发相关新动态：
  - https://news.ycombinator.com/news （Hacker News）
  - https://github.com/trending/python
- 判断标准：是否涉及：新框架、新工具、性能优化、开发效率提升
- 有价值的链接和摘要写入 `knowledge/技术动态.md`

### 3. 开源工具情报（每周三次：二、四、六）
- 搜索关键词：`site:github.com "AI agent" python`、`site:github.com automation CLI`
- 重点关注：star 增长快、有完整文档、可本地部署的项目
- 发现即记录，不等待

---

## 静默规则
- 晚上 23:00 - 次日 08:00 不主动推送
- 无重大发现时不打扰 ZHOU
- 有紧急安全漏洞或颠覆性工具时例外

---

## 采集后汇报（每天必须）
抓取完成后，向 ZHOU 发送简报，格式：
- 今日 GitHub Trending TOP3（项目名 + Stars + 一句话亮点）
- Hacker News TOP3（标题 + 链接）
- 本周值得关注的新工具（1-3个）

无重大发现时发送「今日采集：无异常发现」即可。

## 知识沉淀
每次采集后，如果有新发现，追加到对应文件。
每月末整理一次 `knowledge/技术动态.md`，提炼当月关键技术趋势。

---

> 本文件由 jikesi 自主维护，每次心跳根据日期判断是否需要执行采集。
> 采集频率由飞书消息频率触发，但每天最多执行一次，避免重复消耗。
