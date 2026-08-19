# Hello AI：Python + AI 100 天学习记录

这是一个用 Python 编写的多角色 AI 聊天机器人项目，也是我的 Python 与 AI 应用开发学习记录。

项目会随着每天的学习持续重构：从最初能够调用模型，到逐步引入类型提示、面向对象、日志、数据模型和职责分离，最终形成一个结构清晰、方便扩展的 AI 应用。

当前进度：**Day 14 / 100**

本日主题：**Enum + Message 数据模型 + API 转换 + 职责分离**

---

## 一、项目现在能做什么

- 选择不同的 AI 身份，例如 Python 老师、数据库专家、软件测试专家
- 通过 OpenAI 兼容接口调用大语言模型
- 使用流式输出，实时显示 AI 回复
- 保存多轮对话上下文
- 使用 `Message` 对象统一表示聊天消息
- 使用 `Role` 枚举限制消息角色，减少字符串拼写错误
- 在内部对象和外部 API 数据格式之间进行转换
- 使用日志记录程序运行状态和异常信息

---

## 二、Day 14 学习内容

### 1. 使用 Enum 表示消息角色

以前角色直接写成字符串：

```python
{"role": "user", "content": "你好"}
```

这种写法容易出现拼写错误，例如 `"uesr"`、`"User"` 或其他无效值。

现在使用 `Role` 枚举：

```python
from enum import Enum


class Role(Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"
```

创建消息时使用：

```python
Role.USER
Role.ASSISTANT
Role.SYSTEM
```

这样角色的取值范围更加明确，也更容易被 IDE 检查。

### 2. 使用 Dataclass 表示 Message

聊天记录不再使用普通字典，而是使用自己的数据模型：

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Message:
    role: Role
    content: str
```

一条用户消息：

```python
Message(
    role=Role.USER,
    content="你好"
)
```

这样，消息必须包含清晰的两个字段：

- `role`：消息角色，类型是 `Role`
- `content`：消息内容，类型是 `str`

### 3. 为什么使用 `frozen=True`

`Message` 代表已经发生的聊天记录。消息创建以后，不应该被随意修改：

```python
message = Message(
    role=Role.USER,
    content="你好"
)

# 不允许这样修改
message.content = "hello"
```

`frozen=True` 会让修改操作报错，从而保护历史记录的真实性。

它适合用于表示已经发生的事实，例如：

- 聊天消息
- 日志事件
- 交易记录
- 订单快照

### 4. Message 转换为 API dict

程序内部使用自己的对象模型，但 OpenAI 兼容 API 需要字典格式：

```python
{
    "role": "user",
    "content": "你好"
}
```

因此在 `ChatService` 中增加转换方法：

```python
def _to_api_message(
    self,
    message: Message
) -> dict[str, str]:
    return {
        "role": message.role.value,
        "content": message.content
    }
```

这里要区分：

```python
message.role        # Role.USER，Enum 对象
message.role.value  # "user"，API 需要的字符串
```

整个转换过程是：

```text
Message 对象
    ↓
message.role.value
    ↓
{"role": "user", "content": "你好"}
    ↓
OpenAI 兼容 API
```

这种设计让内部业务模型不直接依赖外部 API 格式。以后如果更换模型供应商，主要修改转换层即可。

### 5. 明确三个模块的职责

#### `message.py`

负责定义公共数据模型：

- `Role` 枚举
- `Message` dataclass

它只关心：**一条消息是什么样子。**

#### `chat_service.py`

负责 AI 服务相关工作：

- 创建 API 客户端
- 把 `Message` 转换为 API dict
- 调用模型
- 处理流式响应
- 输出 AI 回复并返回字符串

它只关心：**如何调用模型。**

#### `chatbot.py`

负责整个聊天流程：

- 展示界面
- 让用户选择 AI 身份
- 接收用户输入
- 维护 `messages` 历史列表
- 创建 `Message` 对象
- 组织 `ChatService` 的调用

它只关心：**聊天流程如何运行。**

---

## 三、当前项目结构

```text
hello_ai/
│
├── chatbot.py          # 程序入口，组织聊天流程
├── chat_service.py     # 模型调用、流式输出、API 数据转换
├── message.py          # Role 枚举和 Message 数据模型
├── roles.py            # AI 角色配置和系统提示词
├── logger.py           # 日志配置
├── config.py           # 模型、接口地址等配置
├── .env                # API 密钥，不提交到 Git
├── .gitignore          # Git 忽略规则
└── README.md           # 项目说明和学习记录
```

模块关系：

```text
                         message.py
                      Role + Message
                       /             \
                      /               \
                     ↓                 ↓
              chatbot.py        chat_service.py
               聊天流程          模型调用与转换
                     \               /
                      \             /
                       ↓           ↓
                    OpenAI 兼容 API
```

---

## 四、多轮聊天的数据流

`messages` 是程序自己维护的聊天历史。模型并不会自动读取 Python 中的列表，每次调用 `chat()` 时，程序都要把完整上下文重新发送给模型。

```text
程序启动
    ↓
创建 Message(Role.SYSTEM, system_prompt)
    ↓
用户输入 question
    ↓
创建 Message(Role.USER, question)
    ↓
append 到 messages
    ↓
chat(messages)
    ↓
ChatService 将 Message 转成 API dict
    ↓
调用模型并获取 response
    ↓
print_stream(response)
    ↓
得到 AI 回复字符串 content
    ↓
创建 Message(Role.ASSISTANT, content)
    ↓
append 到 messages
```

关键顺序：

```python
messages.append(
    Message(
        role=Role.USER,
        content=question
    )
)

response = chat_service.chat(messages)
content = chat_service.print_stream(response)

messages.append(
    Message(
        role=Role.ASSISTANT,
        content=content
    )
)
```

`USER` 必须在调用 `chat()` 之前保存，因为它是本次回答的输入；`ASSISTANT` 必须在模型生成回答之后保存，因为在此之前回复内容还不存在。

---

## 五、`chat()` 和 `print_stream()` 的职责

```text
chat()
    输入：list[Message]
    工作：转换数据并调用模型
    返回：response

print_stream()
    输入：response
    工作：读取流式内容、打印内容、拼接文本
    返回：str

chatbot.py
    工作：把 str 包装成 Message，并保存到历史列表
```

`print_stream()` 不需要接收 `Message`，因为它处理的是模型刚刚返回的 `response`；只有在它返回完整字符串之后，`chatbot.py` 才能创建新的 `Message`。

---

## 六、配置与运行

### 1. 准备环境变量

在项目根目录创建 `.env`：

```env
DASHSCOPE_API_KEY=你的_API_Key
```

不要把真实 API Key 写入代码，也不要提交到 Git。

### 2. 安装依赖

```bash
pip install openai python-dotenv
```

### 3. 启动程序

```bash
python chatbot.py
```

输入 `exit` 可以退出聊天。

---

## 七、100 天学习路线

当前完成：**14 / 100 天**

```text
基础语法与 Python 编程基础       Day 1 - Day 7
函数、模块、异常与配置            Day 8 - Day 10
面向对象、类型提示与日志          Day 11 - Day 12
Dataclass、Enum 与项目重构        Day 13 - Day 14  ← 当前
测试、持久化与工程化              Day 15 - Day 30
Web API 与数据库                  Day 31 - Day 45
RAG、向量数据库与知识库           Day 46 - Day 60
Agent、工具调用与工作流           Day 61 - Day 75
部署、监控与性能优化              Day 76 - Day 90
综合项目与作品集                  Day 91 - Day 100
```

### Day 14 之后的学习方向

- 为 `Message` 和 `ChatService` 编写单元测试
- 抽离 API 客户端接口，方便替换模型供应商
- 增加配置校验和更完善的异常类型
- 将聊天记录保存到文件或数据库
- 增加命令行参数和更友好的交互界面
- 将聊天机器人改造成 Web API
- 学习 RAG、向量数据库和 Agent 工具调用

---

## 八、Day 14 总结

今天表面上学习的是 `Enum`，实际上完成了一次小型架构重构：

```text
字符串角色
    ↓
Role Enum

dict 消息
    ↓
Message dataclass

可随意修改的记录
    ↓
frozen=True 的不可变消息

内部对象直接传 API
    ↓
ChatService 转换层

所有代码混在一起
    ↓
chatbot.py / chat_service.py / message.py 职责分离
```

今天最重要的设计原则：

> 一个方法只负责它应该负责的事情；内部模型和外部接口之间，通过明确的转换层连接。

---

## 学习状态

- [x] 完成 Day 14
- [x] 理解 `Enum` 和 `Role`
- [x] 创建 `Message` dataclass
- [x] 理解 `frozen=True`
- [x] 完成 `Message → API dict` 转换
- [x] 完成 `chatbot.py` / `chat_service.py` / `message.py` 职责分离
- [ ] 提交 Day 14 的 Git 版本

