from openai import OpenAI
from dotenv import load_dotenv
import os
from roles import ROLES
from config import BASE_URL, MODEL_NAME, STREAMING
import logger
import logging

logger = logging.getLogger(__name__)

load_dotenv()

def create_client():
    return OpenAI(
        base_url=BASE_URL,
        api_key=os.getenv("DASHSCOPE_API_KEY")
    )
client = create_client()
# 调用模型，获取AI回复
def chat(messages):
    logger.info("开始调用模型")

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            stream=STREAMING
        )

        logger.info("模型响应创建成功")

        return response

    except Exception as e:
        logger.error(f"调用模型失败：{e}")
        print("调用模型失败，请检查网络连接或API配置。")
        raise


def print_stream(response):
    content = ""
    print("AI：", end="",flush=True)

    for chunk in response:
        if not chunk.choices:
            logger.warning("收到空的响应块")
            continue

        delta = chunk.choices[0].delta.content

        if delta is not None:
            content += delta
            print(delta, end="", flush=True)

    print()
    logger.info("模型流式输出完成")

    return content