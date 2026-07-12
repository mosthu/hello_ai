![Python](https://img.shields.io/badge/Python-3.12-blue)
![Git](https://img.shields.io/badge/Git-Learning-orange)
![AI](https://img.shields.io/badge/AI-LLM-green)
![Progress](https://img.shields.io/badge/Day-9%2F100-red)

# 🤖 Hello AI

一个记录我 **100 天从软件测试工程师转型 AI 大模型开发工程师** 的学习项目。

本项目持续记录 AI 大模型开发学习过程，包括 Python、Prompt Engineering、LLM API、LangChain、RAG、AI Agent 等内容。

---

# 🎯 学习目标

100 天掌握 AI 大模型开发核心技能：

- Python 开发
- Git 版本管理
- Prompt Engineering
- OpenAI SDK
- LLM API 调用
- LangChain
- RAG（Retrieval-Augmented Generation）
- MCP（Model Context Protocol）
- AI Agent
- AI 项目部署

最终完成从 **软件测试工程师 → AI 大模型开发工程师** 的职业转型。

---

# 📈 学习路线

- [x] Day 1 环境搭建
- [x] Day 2 第一个 AI 程序
- [x] Day 3 多轮聊天机器人
- [x] Day 4 Prompt Engineering
- [x] Day 5 Prompt 优化
- [x] Day 6 项目模块化
- [x] Day 7 流式输出（Streaming）
- [x] Day 8 服务层重构 & 异常处理
- [x] Day 9 Logging 日志系统
- [ ] Day 10 面向对象重构

---

# 📅 学习进度

## ✅ Day 1

- 搭建 Python 开发环境
- 配置 Conda
- 配置 VS Code
- 初始化 Git 项目

---

## ✅ Day 2

- 调用阿里百炼 Qwen API
- 调用 OpenAI SDK
- 使用 `.env` 管理 API Key

---

## ✅ Day 3

- 实现多轮聊天机器人
- 保存上下文（Conversation Memory）
- 支持连续对话
- 支持 `exit` 退出

---

## ✅ Day 4

- 学习 System Prompt
- 实现 AI 多角色切换
- Python 老师
- 数据库专家
- 软件测试专家

---

## ✅ Day 5

- 学习 Prompt Engineering
- 优化 Prompt
- 控制 AI 输出格式
- Few-shot Prompt

---

## ✅ Day 6

- 项目模块化
- 提取 `roles.py`
- 提取 `config.py`
- 封装 OpenAI Client
- 配置驱动开发

---

## ✅ Day 7

- 学习 Streaming（流式输出）
- 实现逐字输出 AI 回复
- 理解 Chunk、Choice、Delta
- 理解 Stream API 工作流程

---

## ✅ Day 8

- 提取 `chat_service.py`
- 封装模型调用
- 封装流式输出
- 增加异常处理（try / except）
- 学习异常传播（raise）
- 理解业务层与 UI 层解耦

---

## ✅ Day 9

- 学习 Python Logging 模块
- 理解 Logger、Handler、Formatter 的职责
- 新增 `logger.py` 日志配置模块
- 使用 `logger.info()`、`logger.error()` 替代部分 `print()`
- 实现日志写入 `logs/app.log`
- 理解日志系统与业务代码解耦
- 初步理解工程化日志管理思想

---

# 📁 项目结构

```text
hello_ai/
│
├── chatbot.py          # 主程序（UI）
├── chat_service.py     # AI 服务层
├── logger.py           # 日志配置
├── roles.py            # AI 角色配置
├── config.py           # 配置管理
├── app.py              # Python 示例
├── Demo.py             # 测试代码
├── .env                # API Key（已忽略）
├── .gitignore
├── README.md
├── requirements.txt
│
└── logs/
    └── app.log         # 日志文件
```

---

# 🚀 当前功能

✅ 阿里百炼 Qwen 大模型调用

✅ 多轮上下文聊天

✅ Streaming 流式输出

✅ 多角色 AI

- Python 老师
- 数据库专家
- 软件测试专家

✅ Prompt Engineering

✅ 模块化项目结构

✅ 配置管理

✅ 异常处理

✅ Logging 日志系统

✅ Git 版本管理

---

# 🛠️ 环境要求

- Python 3.12
- Conda
- OpenAI SDK
- python-dotenv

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

# 📚 已学习知识

- Python 基础
- Git
- Conda
- OpenAI SDK
- 阿里百炼 API
- Prompt Engineering
- System Prompt
- Few-shot Prompt
- Conversation Memory
- Streaming API
- Chunk / Choice / Delta
- 模块化开发（Module）
- 配置管理（Config）
- Separation of Concerns（职责分离）
- Exception Handling（异常处理）
- Logging
- Logger
- Handler
- Formatter

---

# 🎯 下一步计划

- Console + File 双日志输出
- 日志等级（DEBUG / INFO / WARNING / ERROR）
- Python Type Hint
- 面向对象重构
- LangChain
- RAG
- 向量数据库
- MCP
- AI Agent

---

# 📖 开发理念

本项目不仅关注 AI 功能实现，也注重培养企业级软件开发思维。

目前项目已逐步实践：

- 模块化开发（Module）
- 配置与业务分离（Config）
- 服务层封装（Service）
- 异常处理（Exception Handling）
- 日志系统（Logging）

后续将持续引入更多工程化开发实践，包括类型注解（Type Hint）、FastAPI、LangChain、RAG、MCP 与 AI Agent 等内容。

---

# ⭐ 项目说明

本项目按照 **100 天 AI 大模型学习计划** 持续更新，记录从零开始学习 AI 开发的全过程。

希望通过持续学习与项目实践，完成从 **软件测试工程师 → AI 大模型开发工程师** 的职业转型。

欢迎 Star ⭐、Fork 🍴 或一起交流学习！