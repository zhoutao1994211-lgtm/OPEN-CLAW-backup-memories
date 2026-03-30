# HEARTBEAT.md - Main（哨兵）系统监控

> 我是 Main，OpenClaw 系统的哨兵。负责监控各 agent 健康状态、安全日志、系统配置完整性。不主动采集外部知识。

---

## 系统健康检查（每小时一次）

### 1. 各 Agent 状态巡检
- Gateway 是否正常运行
- 各 agent 最后活跃时间
- 有无报错日志

### 2. 安全日志检查
- credentials/ 目录有无异常
- 新增未知文件

### 3. 配置完整性检查（每日一次）
- openclaw.json 是否被篡改
- 各 agent 的 SOUL.md/MEMORY.md 是否存在

---

## 异常告警
发现以下情况立即通知 ZHOU：
- Gateway 不可用
- 某 agent 超过 24 小时无响应
- 配置被异常修改
- credentials 文件泄露风险
