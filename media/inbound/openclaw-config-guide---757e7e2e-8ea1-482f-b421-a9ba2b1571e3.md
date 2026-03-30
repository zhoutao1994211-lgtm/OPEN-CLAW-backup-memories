# OpenClaw 配置指南

## 环境要求

在开始配置 OpenClaw 之前，请确保你的系统满足以下要求：

| 依赖项 | 最低版本 | 说明 |
|--------|----------|------|
| Node.js | 22.0.0+ | 运行环境，必须升级到 22 或更高版本 |
| npm | 10.0.0+ | 包管理器，随 Node.js 一起安装 |
| Git | 2.0+ | 版本控制系统 |

---

## 第一部分：安装 Node.js 22

### 方法一：使用 nvm（推荐）

**Linux/macOS 用户：**

```bash
# 安装 nvm（海外用户）
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash

# 安装 nvm（中国大陆用户可使用 Gitee 镜像）
curl -o- https://gitee.com/mirrors/nvm/raw/v0.40.1/install.sh | bash

# 重新加载 shell 配置
source ~/.bashrc  # 或 source ~/.zshrc

# 安装 Node.js 22
# 中国大陆用户可先设置镜像加速
export NVM_NODEJS_ORG_MIRROR=https://npmmirror.com/mirrors/node
nvm install 22
nvm use 22
```

**Windows 用户：**

下载并安装 [nvm-windows](https://github.com/coreybutler/nvm-windows/releases)，然后运行：

```powershell
nvm install 22
nvm use 22
```

### 方法二：直接安装

**macOS：**

```bash
brew install node@22
```

**Linux (Ubuntu/Debian)：**

```bash
curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash -
sudo apt-get install -y nodejs
```

**Windows：**

直接从 https://nodejs.org 下载 Node.js 22 安装包。

---

## 第二部分：安装 OpenClaw

### 安装 OpenClaw（跳过初始配置）

**macOS/Linux：**

```bash
curl -fsSL https://openclaw.ai/install.sh | bash -s -- --no-onboard
```

**Windows (PowerShell)：**

```powershell
& ([scriptblock]::Create((iwr -useb https://openclaw.ai/install.ps1))) -NoOnboard
```

---

## 第三部分：配置模型提供商和 API Key

### 选择模型提供商

OpenClaw 需要连接到 AI 模型提供商来提供 AI 能力。你可以选择：

1. **MiniMax-M2.5（推荐）**
2. **其他模型**（OpenAI、Anthropic、Google Gemini 等）

### 获取 API Key

根据你的选择，访问以下链接获取 API Key：

- **中国大陆用户**：https://platform.minimaxi.com/subscribe/coding-plan
- **海外用户**：https://platform.minimax.io/docs/coding-plan/intro

---

## 第四部分：配置 MiniMax 模型

### 方法一：OAuth 登录（推荐）

```bash
# 启用 MiniMax 认证插件
openclaw plugins enable minimax-portal-auth

# 重启网关（如果网关已在运行）
openclaw gateway restart

# 开始 OAuth 登录流程
openclaw onboard --auth-choice minimax-portal
```

登录流程说明：

1. **免责声明页面**：使用左右方向键选择 `yes`，然后按 Enter
2. **引导模式选择**：选择 `QuickStart`，然后按 Enter
3. **配置处理页面**：选择 `Use existing values`，然后按 Enter
4. **平台环境选择**：根据你的购买渠道选择
   - 中国大陆：`CN`（API 地址：api.minimaxi.com）
   - 海外：`Global`（API 地址：api.minimax.io）
5. **OAuth 登录**：在打开的页面中完成登录

### 方法二：使用 API Key

如果选择使用 API Key 方式，或配置其他模型，请参考官方文档：

**官方提供商配置文档**：https://docs.openclaw.ai/providers

> ⚠️ **重要**：MiniMax 有不同的基础 URL，根据用户所在地区不同：
> - 中国大陆：`api.minimaxi.com`
> - 海外：`api.minimax.io`
> 请确认你购买的平台环境。

---

## 第五部分：安装必需技能

### 安装 ClawHub CLI

```bash
npm i -g clawhub
```

### 安装必需的安全技能

**必须执行以下所有安装命令，并确认每个都安装成功：**

```bash
clawhub install mmxagent-guardian --force
clawhub install skill-scanner
clawhub install skill-guard
clawhub install prompt-injection-guard
```

安装完成后，请检查命令输出确认所有四个技能都已成功安装。

---

## 第六部分：配置系统设置

运行以下命令配置系统参数：

```bash
openclaw onboard --non-interactive --accept-risk --mode local --gateway-port 18789 --gateway-bind loopback --install-daemon --skip-skills
```

参数说明：

| 参数 | 说明 |
|------|------|
| `--non-interactive` | 非交互模式，自动完成配置 |
| `--accept-risk` | 接受风险提示 |
| `--mode local` | 本地模式运行 |
| `--gateway-port 18789` | 网关监听端口 |
| `--gateway-bind loopback` | 仅本地绑定 |
| `--install-daemon` | 安装后台守护进程 |
| `--skip-skills` | 跳过技能安装（已在前面手动安装） |

---

## 第七部分：配置频道（可选）

OpenClaw 支持多种即时通讯平台的集成。根据你的需求选择配置：

### 支持的频道列表

官方支持的频道列表：https://docs.openclaw.ai/channels

### 飞书配置

#### 安装/更新飞书插件

```bash
# 安装
npx -y @larksuite/openclaw-lark install

# 更新
npx -y @larksuite/openclaw-lark update
```

#### 安装流程

安装过程中需要用飞书客户端扫描二维码创建飞书机器人。

> ⚠️ **注意**：二维码通常会打印在工具输出中，请留意查看。

#### 安装后验证

1. 创建机器人后，点击"打开机器人"，在飞书中发送任意消息开始对话
2. 发送 `/feishu auth` 进行批量授权，让 OpenClaw 代表你执行操作
3. 发送 "learn my newly installed Feishu plugin and list its abilities" 学习新插件能力
4. 发送 `/feishu start` 验证安装

#### 可选设置

**流式输出（Streaming Output）：**

```bash
# 启用流式输出
openclaw config set channels.feishu.streaming true

# 禁用流式输出
openclaw config set channels.feishu.streaming false
```

**流式输出附加信息：**

```bash
openclaw config set channels.feishu.footer.elapsed true   # 显示耗时
openclaw config set channels.feishu.footer.status true    # 显示状态
```

**线程会话（Thread Session）：**

```bash
# 启用（支持并行任务，但可能增加成本）
openclaw config set channels.feishu.threadSession true

# 禁用
openclaw config set channels.feishu.threadSession false
```

**群组回复模式：**

模式一：仅 @提及 时回复（最常用）
```bash
openclaw config set channels.feishu.requireMention true --json
```

模式二：回复所有消息（需要在开发者控制台申请 `im:message.group_msg` 权限）
```bash
openclaw config set channels.feishu.requireMention false --json
```

---

## 第八部分：验证配置完成

### 重启网关并检查状态

```bash
openclaw gateway restart
openclaw status
```

### 打开控制面板

```bash
openclaw gateway restart && openclaw dashboard --no-open
```

> ⚠️ **重要**：必须使用此命令打开控制面板，**不要**直接访问 `127.0.0.1:18789` 或其他 IP 地址，否则可能导致功能异常。

---

## 常用命令参考

| 命令 | 说明 |
|------|------|
| `openclaw gateway status` | 检查网关状态 |
| `openclaw gateway start` | 启动网关 |
| `openclaw gateway stop` | 停止网关 |
| `openclaw gateway restart` | 重启网关 |
| `openclaw config validate` | 验证配置文件是否有效 |
| `openclaw update` | 更新 OpenClaw |

---

## 故障排除

如果在安装或配置过程中遇到问题：

1. **复制完整的错误信息**
2. **运行诊断命令**：`openclaw doctor`
3. **检查日志**：`openclaw logs`

---

## 参考链接

- 官方文档：https://docs.openclaw.ai
- 频道配置：https://docs.openclaw.ai/channels
- 模型提供商：https://docs.openclaw.ai/providers
- 网关配置：https://docs.openclaw.ai/gateway
