from openai import OpenAI
from dotenv import load_dotenv
import os
from roles import ROLES
from config import BASE_URL, MODEL_NAME, STREAMING

load_dotenv()

def create_client():
    return OpenAI(
        base_url=BASE_URL,
        api_key=os.getenv("DASHSCOPE_API_KEY")
    )
client = create_client()
# 调用模型，获取AI回复
def chat(messages):
    try:
        return client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            stream=STREAMING
        )
    except Exception as e:
        print("调用模型失败：", e)
        raise


def print_stream(response):
    content = ""

    print("AI：", end="",flush=True)

    for chunk in response:
        if not chunk.choices:
            continue

        delta = chunk.choices[0].delta.content

        if delta is not None:
            content += delta
            print(delta, end="", flush=True)

    print()

    return content