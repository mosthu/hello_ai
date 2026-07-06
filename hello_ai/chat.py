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


#规则代理模式
from ollama import chat

response = chat(
    model="deepseek-r1:14b",
    messages=[
        {
            "role": "user",
            "content": "你好，请介绍一下自己。"
        }
    ]
)

print(response.message.content)


# import httpx

# client = httpx.Client(trust_env=False)

# response = client.get("http://127.0.0.1:11434/api/tags")

# print(response.status_code)
# print(response.text)

