from openai import OpenAI
from dotenv import load_dotenv
import os
from config import BASE_URL, MODEL_NAME, STREAMING
import logging
from message import Message

logger = logging.getLogger(__name__)


load_dotenv()

class ChatService:

    def __init__(self: 'ChatService') -> None:
        self.client = self._create_client()

    def _create_client(self: 'ChatService') -> OpenAI:
        return OpenAI(
            base_url=BASE_URL,
            api_key=os.getenv("DASHSCOPE_API_KEY")
        )
    def _to_api_message(
        self,
        message: Message
    ) -> dict[str, str]:
        return {
            "role": message.role.value,
            "content": message.content
        }
    # 调用模型，获取AI回复
    def chat(self, messages: list[Message]) -> object:
        """
        调用模型，获取AI回复
        Args:
            messages: 聊天消息列表，每条消息包含 role 和 content。
        Returns:
            OpenAI 返回的聊天响应对象
        """
        logger.info("开始调用模型")
        api_messages = [
            self._to_api_message(message) 
            for message in messages
        ]
        

        try:
            response = self.client.chat.completions.create(
                model=MODEL_NAME,
                messages=api_messages,
                stream=STREAMING
            )

            logger.info("模型响应创建成功")

            return response

        except Exception as e:
            logger.error(f"调用模型失败：{e}")
            raise


    def print_stream(self, response: object) -> str:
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
    