# 🤖 Hello AI

这是我的 AI 大模型学习项目。

项目按照 **100 天 AI 大模型开发学习计划** 持续迭代，从零开始构建一个功能不断完善的 AI 聊天机器人，并学习大模型开发相关技术。

---

# 🎯 学习目标

100 天完成 AI 大模型开发学习，掌握：

- Python 开发
- Git 版本管理
- Prompt Engineering
- LLM API 调用
- AI Agent 开发
- RAG（检索增强生成）
- MCP（Model Context Protocol）
- AI 项目部署

最终实现从**软件测试工程师**转型为**AI 大模型开发工程师**。

---

# 🚀 当前已实现

- ✅ 调用阿里百炼 Qwen 大模型
- ✅ 多轮上下文对话
- ✅ AI 多角色聊天
- ✅ Prompt Engineering
- ✅ 模块化项目结构
- ✅ Git 版本管理

---

# 📈 学习路线

- [x] Day 1 环境搭建
- [x] Day 2 第一个 AI 程序
- [x] Day 3 多轮聊天机器人
- [x] Day 4 AI 多角色聊天
- [x] Day 5 Prompt Engineering
- [x] Day 6 项目模块化重构
- [ ] Day 7 Streaming 流式输出
- [ ] Day 8 对话历史持久化
- [ ] Day 9 LangChain 入门
- [ ] Day 10 RAG 知识库

---

# 📅 学习进度

## ✅ Day 1

- 搭建 Python 开发环境
- 配置 Conda
- 配置 VS Code
- 初始化 Git 项目

---

## ✅ Day 2

- 调用本地 DeepSeek（Ollama）
- 调用阿里百炼 Qwen API
- 使用 `.env` 管理 API Key

---

## ✅ Day 3

- 实现多轮聊天机器人
- 保存上下文（messages）
- 支持连续对话
- 支持 `exit` 退出程序

---

## ✅ Day 4

- 学习 System Prompt
- 实现 AI 多角色切换
- 支持 Python 老师、数据库专家、软件测试专家
- 使用 `main()` 函数重构程序结构

---

## ✅ Day 5

- 学习 Prompt Engineering 基础
- 优化各角色 Prompt
- 控制 AI 输出格式
- 学习 Few-shot Prompt 思想

---

## ✅ Day 6

- 将 AI 身份配置抽离到 `roles.py`
- 将项目配置抽离到 `config.py`
- 封装 OpenAI Client（`create_client()`）
- 使用配置驱动管理 AI 角色
- 优化项目目录结构
- 学习模块化开发（Module）
- 学习配置管理（Config）
- 学习代码解耦（Separation of Concerns）

---

# 📁 项目结构

```text
hello_ai/
│
├── chatbot.py          # 多角色聊天机器人
├── chat.py             # 基础聊天示例
├── app.py              # Python 示例
├── roles.py            # AI 身份配置
├── config.py           # 项目配置
├── .env                # API Key（Git 忽略）
├── .gitignore
├── README.md
└── requirements.txt
```

---

# ⚙️ 技术栈

- Python 3.12
- Conda
- Git
- OpenAI SDK
- python-dotenv
- Qwen API（阿里百炼）

---

# 🚀 安装

安装依赖：

```bash
pip install -r requirements.txt
```

---

# ▶️ 运行项目

```bash
python chatbot.py
```

---

# 📚 已学习内容

- Python 基础
- Git 版本管理
- Conda 环境管理
- Ollama 本地模型
- Qwen API（阿里百炼）
- OpenAI SDK
- Prompt Engineering
- Conversation Memory（上下文管理）
- System Prompt
- 多角色 AI
- 模块化开发（Module）
- 配置管理（Config）

---

# ✨ 当前功能

- 🤖 云端调用 Qwen 大模型
- 💬 多轮上下文聊天
- 👨‍🏫 Python 老师
- 🗄️ 数据库专家
- 🧪 软件测试专家
- 🎭 AI 身份切换
- 📝 Prompt Engineering
- ⚙️ 模块化项目结构
- 🔐 `.env` 管理 API Key
- 📦 Git 版本管理

---

# 🎯 下一阶段

- Streaming 流式输出
- 聊天记录保存
- LangChain
- RAG
- Agent
- MCP
- Web UI（Streamlit）
- AI 项目部署

---

> 持续更新中...
>
> **Day 6 / 100**