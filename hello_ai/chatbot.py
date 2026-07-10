from openai import OpenAI
from dotenv import load_dotenv
import os
from roles import ROLES
from config import BASE_URL, MODEL_NAME

load_dotenv()

def create_client():
    return OpenAI(
        base_url=BASE_URL,
        api_key=os.getenv("DASHSCOPE_API_KEY")
    )


def main():
    client = create_client()
    

    print("=" * 40)
    print("🤖 AI 多角色聊天机器人")
    print("=" * 40)

    choice = input(
    "请选择AI身份（1.Python老师 2.数据库专家 3.软件测试专家 ）："
)

    if choice not in ROLES:
        print("输入错误！")
        return

    role = ROLES[choice]

    print(f"你已选择 {role['name']} 身份。")

    system_prompt = role["prompt"]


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
            model=MODEL_NAME,
            messages=messages,
            stream=True
        )

        # 输出AI回复
        content = ""
        # for chunk in response:
        #     print(len(chunk.choices), chunk)
        print("AI：", end="")

        for chunk in response:

            if not chunk.choices:
                continue

            delta = chunk.choices[0].delta.content

            if delta:
                content += delta
                print(delta, end="", flush=True)

        print()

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


