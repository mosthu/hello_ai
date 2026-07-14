from roles import ROLES
from logger import logger
from chat_service import ChatService


def main()-> None:
    chat_service = ChatService()#初始化创建chat_service对象

    logger.info("🤖 AI 多角色聊天机器人 启动")
    print("=" * 40)
    print("🤖 AI 多角色聊天机器人")
    print("=" * 40)

    choice = input(
    "请选择AI身份（1.Python老师 2.数据库专家 3.软件测试专家 ）："
    ).strip()

    if choice not in ROLES:
        logger.error(f"用户输入了非法角色编号：{choice}")
        print("无效的选择,请重新输入")
        return

    role = ROLES[choice]

    logger.info(f"用户选择角色：{role['name']}")

    system_prompt = role["prompt"]


    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # 用户输入问题并获取AI回复
    while True:
        question = input("你：").strip()

        if question.lower() == "exit":
            logger.info("用户退出程序")
            print("程序结束，再见！")
            break

        # 保存用户信息
        messages.append(
            {
                "role": "user",
                "content": question
            }
        )
        logger.info(f"收到用户输入，长度：{len(question)}")
       
        try:
            response = chat_service.chat(messages)
            content = chat_service.print_stream(response)
            logger.info("AI 回复完成")

        except Exception as e:
            logger.error(f"调用AI模型失败：{e}")
            print("AI：网络异常，请稍后重试。")
            continue
        
        # 保存 AI回复
        messages.append(
                {
                    "role": "assistant",
                    "content": content
                }
            )
if __name__ == "__main__":
    main()


# print("AI Chat 启动成功！")\
# question = input("你：")

# print(type(question))
# print(question)


# while True:
#     question = input("你：")

#     if question == "exit":
#         print("程序结束，再见！")
#         break

#     print("你刚才说的是：", question)

# messages = [{"role": "system", "content": "你是一位专业的 Python 老师，请用简单易懂的方式回答问题。"}]
# messages = [
#     {
#         "role": "system",
#         "content": "你是一位拥有20年经验的数据库专家，擅长 MySQL、Oracle、PostgreSQL，请回答专业且准确。"
#     }
# ]


