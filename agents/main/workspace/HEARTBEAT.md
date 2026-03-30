# HEARTBEAT.md - Main 哨兵健康检查

## 每5分钟健康巡检

当收到心跳检测时，执行以下检查：

```
1. 检查腾讯云服务状态：
   - curl -s -o /dev/null -w "%{http_code}" http://134.175.73.131:5001/
   - curl -s -o /dev/null -w "%{http_code}" http://134.175.73.131:5000/

2. 检查 OpenClaw Gateway：
   - curl -s http://localhost:18789/health

3. 检查磁盘空间：
   - df -h

4. 如发现异常，在飞书通知 ZHOU
```

## 每日报告（早上9点）

```
生成昨日系统运行报告：
- 各服务正常运行时间
- 任何异常记录
- Agent 活跃状态
```

---

## 心跳状态追踪

追踪文件：memory/heartbeat-state.json

```json
{
  "lastChecks": {
    "services": null,
    "gateway": null,
    "daily-report": null
  }
}
```

---

## 静默规则

- 晚上23:00-早上08:00 不主动推送，除非紧急
- 如果所有检查正常，不主动汇报（静默模式）
- 只有发现问题才通知
