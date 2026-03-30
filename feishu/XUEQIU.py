import lark_oapi as lark
import json
import os
from datetime import datetime

# 老板飞书 ID
BOSS_ID = "ou_9c391e720ed4088c95681ebeada5dba1"

# SHARED.md 路径
SHARED_PATH = r"C:\Users\Administrator\.claude\projects\C--Users-Administrator\memory\SHARED.md"

# 群 ID（"周涛"群）
GROUP_ID = None  # 需要从消息中获取或手动配置

# 员工配置（按当前 agent 体系）
EMPLOYEES = {
    "main":    {"name": "Sentinel", "role": "系统安全守护者", "task_type": "安全/系统"},
    "huangzi": {"name": "皇子",     "role": "科技专家",        "task_type": "技术/AI"},
    "mangseng": {"name": "盲僧",    "role": "资本市场专家",   "task_type": "金融/房地产"},
    "jikesi":  {"name": "贾克斯",  "role": "成长中学徒",     "task_type": "学习/成长"},
    "gulu":    {"name": "咕噜",     "role": "流浪旅行者",    "task_type": "见闻/体验"},
    "xueqiu":  {"name": "雪球",    "role": "设计师",         "task_type": "设计/视觉"},
    "timo":    {"name": "提莫",    "role": "秘书",           "task_type": "任务跟踪/会议记录"},
}

def update_shared_md(task_id, task_content, assignee, status="待处理"):
    """更新 SHARED.md 任务列表"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    new_task = f"""
## 任务 {task_id}
- 内容: {task_content}
- 分配给: {assignee} ({EMPLOYEES.get(assignee, {}).get('name', assignee)})
- 状态: {status}
- 创建时间: {timestamp}
"""
    try:
        if os.path.exists(SHARED_PATH):
            with open(SHARED_PATH, "r", encoding="utf-8") as f:
                content = f.read()
        else:
            content = "# 团队共享任务列表\n"
        # 在第一个 ## 任务 之前插入，或追加到末尾
        if "## 任务" in content:
            parts = content.split("## 任务", 1)
            content = parts[0] + "## 任务" + new_task + "## 任务".join(parts[1:])
        else:
            content += new_task
        with open(SHARED_PATH, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"[XUEQIU] 更新SHARED.md失败: {e}")
        return False

def parse_command(text):
    """解析老板指令，返回 (任务类型, 任务内容, 分配给谁)
    根据关键词智能路由到对应 agent
    """
    text = text.strip().lower()

    # 关键词路由表
    routes = [
        # 技术/AI -> huangzi
        (["技术", "代码", "编程", "ai", "model", "api", "软件", "bug", "功能",
          "程序", "开发", "电脑", "网络", "服务器", "token", "key", "网站"], "huangzi"),
        # 金融/房地产 -> mangseng
        (["投资", "金融", "钱", "股票", "基金", "资本", "房产", "房地产", "理财",
          "收益", "财务", "银行", "贷款", "利率", "债券", "经济"], "mangseng"),
        # 设计/视觉 -> xueqiu
        (["设计", "视觉", "界面", "ui", "ux", "颜色", "布局", "图片", "海报",
          "文案", "设计图", "封面"], "xueqiu"),
        # 秘书任务 -> timo（跟踪/会议/记录）
        (["任务", "会议", "记录", "提醒", "跟踪", "进度", "完成", "安排",
          "待办", "todo", "日程", "计划"], "timo"),
        # 学习/成长 -> jikesi
        (["学习", "研究", "成长", "了解", "看看", "查查", "帮我", "学学"], "jikesi"),
        # 体验/见闻 -> gulu
        (["旅行", "旅游", "体验", "去过", "世界", "地方", "推荐"], "gulu"),
        # 系统/安全 -> main
        (["安全", "系统", "账号", "权限", "配置", "设置", "账号"], "main"),
    ]

    # 遍历路由表，找关键词匹配
    for keywords, agent_id in routes:
        for kw in keywords:
            if kw.lower() in text or kw in text:
                task_type = EMPLOYEES.get(agent_id, {}).get("task_type", "其他")
                return (task_type, text, agent_id)

    # 默认交给 jikesi（成长中学徒，什么都能干）
    return (EMPLOYEES["jikesi"]["task_type"], text, "jikesi")

def reply_to_group(client, group_id, message_id, text):
    """在群里回复消息"""
    try:
        resp = client.im.v1.message.create(
            lark.im.v1.MessageCreateRequest(
                receive_id_type="chat_id",
                request_body=lark.im.v1.MessageCreateRequestBody(
                    receive_id=group_id,
                    msg_type="text",
                    content=json.dumps({"text": text})
                )
            )
        )
        return resp
    except Exception as e:
        print(f"[XUEQIU] 回复失败: {e}")
        return None

def do_p2_im_message_receive_v1(data: lark.im.v1.P2ImMessageReceiveV1) -> None:
    """接收私信/群聊消息"""
    try:
        print(f'[XUEQIU] 收到消息: {lark.JSON.marshal(data, indent=4)}')

        # 获取消息内容
        message = data.event.message
        if not message:
            return

        msg_type = message.message_type
        content = message.content
        chat_id = message.chat_id
        sender_id = message.sender.id if message.sender else None

        print(f"[XUEQIU] 消息类型: {msg_type}, 发送者: {sender_id}, 群: {chat_id}")

        # 解析消息内容
        if msg_type == "text":
            msg_data = json.loads(content)
            text = msg_data.get("text", "").strip()
            print(f"[XUEQIU] 文本内容: {text}")

            # 检查是否被 @ 或者来自老板（私信）
            is_group_at = "@xueqiu" in text.lower() or "@雪球" in text
            is_boss = sender_id == BOSS_ID

            # 老板在群里发指令 或 私信给雪球
            if (is_group_at and is_boss) or (is_boss and "chat_id" not in str(data.event).lower()):
                print(f"[XUEQIU] 识别到老板指令: {text}")

                # 解析任务
                task_type, task_content, assignee = parse_command(text)
                task_id = datetime.now().strftime("%Y%m%d%H%M%S")
                assignee_name = EMPLOYEES.get(assignee, {}).get("name", assignee)

                # 更新 SHARED.md
                update_shared_md(task_id, task_content, assignee)

                # 构造回复
                assignee_role = EMPLOYEES.get(assignee, {}).get("role", "未知")
                reply = f"""【任务已接收】
👤 老板: {text}
📋 任务类型: {task_type}
👥 分配给: @{assignee_name}（{assignee_role}）
🆔 任务ID: {task_id}
⏳ 状态: 处理中

@{assignee_name}，请查收任务并更新进度！"""

                print(f"[XUEQIU] 回复内容: {reply}")

        else:
            print(f"[XUEQIU] 其他消息类型: {msg_type}")

    except Exception as e:
        print(f"[XUEQIU] 处理消息异常: {e}")
        import traceback
        traceback.print_exc()

def do_message_event(data: lark.CustomizedEvent) -> None:
    """接收其他事件"""
    print(f'[XUEQIU] 收到事件: {lark.JSON.marshal(data, indent=4)}')

# 构建事件处理器
event_handler = lark.EventDispatcherHandler.builder("", "") \
    .register_p2_im_message_receive_v1(do_p2_im_message_receive_v1) \
    .register_p1_customized_event("out_approval", do_message_event) \
    .build()

def main():
    """启动雪球机器人"""
    print("[XUEQIU] 雪球机器人启动中...")
    cli = lark.ws.Client(
        "cli_a935f0d21238dcbd",
        "6Wtae6ZHcTU9MSM2uH2nsew0q7PPc7kw",
        event_handler=event_handler,
        log_level=lark.LogLevel.DEBUG
    )
    print("[XUEQIU] 雪球机器人已启动，等待消息...")
    cli.start()

if __name__ == "__main__":
    main()
