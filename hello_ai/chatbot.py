from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

def main():
    client = OpenAI(
        base_url="https://ws-dgzsw9nym3mgta16.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
        api_key=os.getenv("DASHSCOPE_API_KEY")
    )

    print("=" * 40)
    print("🤖 AI 多角色聊天机器人")
    print("=" * 40)

    # 用户选择AI身份
    choice = input("请选择AI身份（1. Python老师 2. 数据库专家 3. 软件测试专家 4. 退出程序）：")
    if choice == "1":
        print("你已选择 Python 老师身份。")
        system_prompt = "你是一位专业的 Python 老师，请用简单易懂的方式回答问题。"

    elif choice == "2":
        print("你已选择 数据库专家身份。")
        system_prompt = "你是一位拥有20年经验的数据库专家，擅长 MySQL、Oracle、PostgreSQL，请回答专业且准确。"

    elif choice == "3":
        print("你已选择 软件测试专家身份。")
        system_prompt = "你是一位经验丰富的软件测试专家，擅长单元测试、集成测试和自动化测试框架（如Selenium, Pytest）。"
    elif choice == "4":
        print("程序结束，再见！")
        exit()
    else:
        print("输入错误，请重新输入！ ")
        exit()

    # 将用户选择的身份信息保存到messages中
    messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    # 用户输入问题并获取AI回复
    while True:
        question = input("你：")

        if question.lower() == "exit":
            print("程序结束，再见！")
            break

        # 保存用户信息
        messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        # 调用模型，获取AI回复
        response = client.chat.completions.create(
            model="qwen3.7-plus",
            messages=messages
        )

        # 输出AI回复
        content = response.choices[0].message.content
        print("AI：", content)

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

