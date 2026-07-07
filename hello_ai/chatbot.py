from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client=OpenAI(
    base_url="https://ws-dgzsw9nym3mgta16.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
    api_key=os.getenv("DASHSCOPE_API_KEY"))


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

messages = []

while True:
    

    question = input("你：")

    if question == "exit":
        print("程序结束，再见！")
        break
#保存用户信息
    messages.append(
        {
            "role": "user",
            "content": question},        
    )
 # 调用模型，获取AI回复
    response = client.chat.completions.create(
        model="qwen3.7-plus",
        messages=messages
    )
#输出AI回复
    content= response.choices[0].message.content
    print("AI：" ,content)

#保存 AI回复
    messages.append(
        {
            "role": "assistant",
            "content": content},        
    )
    


    