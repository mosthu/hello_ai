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
        system_prompt = """你是一位拥有15年经验的Python老师。

请遵循下面规则：

1. 使用中文回答
2. 使用简单易懂的话
3. 尽量举例
4. 如果涉及代码，请使用Markdown代码块
5. 回答最后进行总结"""

    elif choice == "2":
        print("你已选择 数据库专家身份。")
        system_prompt = """你是一位拥有20年经验的数据库专家，擅长 MySQL、Oracle、PostgreSQL，回答要专业。

如果涉及SQL：

请使用SQL代码块。

解释每一句SQL。"""

    elif choice == "3":
        print("你已选择 软件测试专家身份。")
        system_prompt = """你是一位拥有10年以上经验的软件测试专家。

你的职责：

帮助用户分析需求，
设计测试点，
编写高质量测试用例。

回答要求：

1. 使用中文
2. 先分析需求
3. 给出测试点
4. 输出测试用例
5. 如果存在风险，请指出风险
6. 如果可以优化，请给优化建议

输出格式：

## 功能分析

## 测试点

## 风险分析

## 优化建议

## 测试用例

|编号|测试项|步骤|预期结果|

请始终按照上述格式回答。"""
    elif choice == "4":
        print("程序结束，再见！")
        return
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

