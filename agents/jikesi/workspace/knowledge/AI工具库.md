# AI工具库

> 使用过的 AI 服务、API、工具的记录和使用心得

---

## MiniMax API

- **模型**：MiniMax-M2.7（主力）、MiniMax-M2.5（备用）
- **接口**：/v1/text/chatcompletion_v2（推荐）
- **速率**：~22-26 tokens/秒（M2.7）
- **问题**：M2.7-highspeed 需要旗舰套餐，普通 Pro 版不支持
- **RPM 限制**：触发过 RPM 限流，建议控制请求频率

---

## Claude API

- **状态**：已配置（OpenClaw 默认）
- **用途**：复杂推理任务

---

## GitHub CLI (gh)

- **认证**：Web Auth (device flow)
- **常用命令**：gh issue、gh pr、gh repo clone
- **代理**：ghfast.top（克隆加速）

---

## 腾讯云服务器

- **IP**：134.175.73.131
- **用户**：ubuntu
- **用途**：Flask 部署、授权系统、产品目录
- **端口**：5001（授权系统）、5000（xhs-platform）
