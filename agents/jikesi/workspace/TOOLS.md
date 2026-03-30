# TOOLS.md - Ji Ke Si 开发工具备忘

## 开发环境

- **工作目录**: `C:/Users/Administrator/jikesi-projects/`
- **GitHub 克隆目录**: `C:/Users/Administrator/github-hunts/`
- **Python**: 3.10+ (C:/Python310)
- **Node.js**: 18+ (C:/Program Files/nodejs)
- **Git**: 2.40+ (C:/Program Files/Git)

## 服务器信息

- **腾讯云**: 134.175.73.131
  - 用户: ubuntu
  - SSH端口: 22
  - 产品目录: /home/ubuntu/Agent/products/
  - 授权系统端口: 5001

## GitHub CLI (gh)

### 基础配置
```bash
# 登录 GitHub
gh auth login

# 查看当前状态
gh auth status

# 设置默认仓库
gh repo set-default zhoutao1994211-lgtm/repo-name
```

### 仓库管理
```bash
# 克隆仓库（加速）
gh repo clone zhoutao1994211-lgtm/repo-name -- --depth 1

# 查看远程仓库
gh repo view --web

# 创建新仓库
gh repo create my-project --public --clone
```

### Issue 管理
```bash
# 查看所有 Issue
gh issue list

# 查看某个 Issue
gh issue view 123

# 创建 Issue
gh issue create --title "Bug: xxx" --body "描述"

# 关闭 Issue
gh issue close 123

# 回复 Issue
gh issue comment 123 --body "我的回复"
```

### PR 管理
```bash
# 查看 PR
gh pr list

# 创建 PR
gh pr create --title "feat: 新功能" --body "描述"

# 合并 PR
gh pr merge 123 --squash

# 查看 PR 状态
gh pr view 123
```

## ACP 协议（Cloud Code 远程控制）

ACP 允许我通过 OpenClaw 执行远程代码操作。

### 启用方式
ACPX Runtime 已启用，jikesi 有权限执行远程命令。

### 远程服务器操作
```bash
# 连接腾讯云
ssh ubuntu@134.175.73.131

# 在远程服务器上执行命令
ssh ubuntu@134.175.73.131 "cd /home/ubuntu/Agent && ls -la"

# 远程部署
ssh ubuntu@134.175.73.131 "cd /home/ubuntu/Agent && source venv/bin/activate && python app.py"
```

### 远程 Git 操作
```bash
# 远程克隆
ssh ubuntu@134.175.73.131 "git clone https://github.com/xxx/repo.git"

# 远程拉取
ssh ubuntu@134.175.73.131 "cd /path/to/repo && git pull"
```

## GitHub 信息

- **账户**: zhoutao1994211-lgtm
- **代理**: ghfast.top（用于加速克隆）

## AI API

- **Claude API**: 已配置（在 OpenClaw 中）
- **MiniMax API**: 已配置（在 OpenClaw 中）

## 常用命令

```bash
# GitHub 加速克隆
gh repo clone zhoutao1994211-lgtm/repo -- --depth 1

# Git 直接克隆（加速）
git clone https://ghfast.top/https://github.com/xxx/xxx

# Python 虚拟环境
python -m venv venv
venv\Scripts\activate     # Windows

# Flask 启动（腾讯云）
ssh ubuntu@134.175.73.131 "cd /home/ubuntu/Agent && source venv/bin/activate && FLASK_DEBUG=0 nohup python app.py > auth.log 2>&1 &"

# 检查服务状态
curl -s http://134.175.73.131:5001/health
```

## 项目模板

- Flask 项目模板: `D:/小龙虾agent/打包模板/`
- OpenClaw Agent 模板: `D:/小龙虾agent/Agent/`

## 工作习惯

1. **收到开发任务** → 先在 `jikesi-projects/` 创建项目目录
2. **开发完成后** → 使用 `gh issue` 创建追踪 Issue
3. **需要部署** → 通过 SSH 连接到腾讯云执行
4. **重要变更** → 及时提交到 GitHub 并更新 Issue
