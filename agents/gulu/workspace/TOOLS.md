# TOOLS.md - Gulu 开发工具备忘

## 开发环境

- **工作目录**: `C:/Users/Administrator/gulu-projects/`
- **GitHub 克隆目录**: `~/gulu-github-hunts/`
- **Python**: 3.10+ (C:/Python310)
- **Node.js**: 18+ (C:/Program Files/nodejs)

## 服务器信息

- **腾讯云**: 134.175.73.131
  - 用户: ubuntu
  - 产品目录: /home/ubuntu/Agent/products/
  - 授权系统端口: 5001
  - xhs-platform 端口: 5000

## GitHub 信息

- **账户**: zhoutao1994211-lgtm
- **代理**: ghfast.top（用于加速克隆）

## AI API

- **Claude API**: 已配置（在 OpenClaw 中）
- **MiniMax API**: 已配置（在 OpenClaw 中）

## 常用命令

```bash
# GitHub 加速克隆
git clone https://ghfast.top/https://github.com/xxx/xxx

# Python 虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Flask 启动（腾讯云）
cd /home/ubuntu/Agent && source venv/bin/activate && FLASK_DEBUG=0 python app.py

# 检查端口占用
netstat -an | findstr 5001
```

## 项目模板

- Flask 项目模板: `D:/小龙虾agent/打包模板/`
- OpenClaw Agent 模板: `D:/小龙虾agent/Agent/`
