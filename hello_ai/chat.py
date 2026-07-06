#全局代理模式
# import requests

# url = "http://127.0.0.1:11434/api/chat"

# data = {
#     "model": "deepseek-r1:14b",
#     "messages": [
#         {
#             "role": "user",
#             "content": "你好，请介绍一下自己。"
#         }
#     ],
#     "stream": False
# }

# response = requests.post(
#     url,
#     json=data,
#     proxies={"http": None, "https": None}  # 不使用系统代理
# )


# #规则代理模式
# from ollama import chat

# response = chat(
#     model="deepseek-r1:14b",
#     messages=[
#         {
#             "role": "user",
#             "content": "你好，请介绍一下自己。"
#         }
#     ]
# )

# print(response.message.content)

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.getenv("DASHSCOPE_API_KEY")

if not api_key:
    raise ValueError("未找到 DASHSCOPE_API_KEY，请检查 .env 文件。")

client = OpenAI(
    base_url="https://ws-dgzsw9nym3mgta16.cn-beijing.maas.aliyuncs.com/compatible-mode/v1",
    api_key=api_key
)

completion = client.chat.completions.create(
    model="qwen3.7-plus",
    messages=[
        {
            "role": "user",
            "content": "你好，请介绍一下自己。"
        }
    ],
    stream=True
)

for chunk in completion:
    if not chunk.choices:
        continue

    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)

# import httpx

# client = httpx.Client(trust_env=False)

# response = client.get("http://127.0.0.1:11434/api/tags")

# print(response.status_code)
# print(response.text)

