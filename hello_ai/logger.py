import logging
import os

# 创建 logs 文件夹
os.makedirs("logs", exist_ok=True)

# 创建一个项目统一的 Logger
logger = logging.getLogger("hello_ai")
logger.setLevel(logging.INFO)

# 防止重复添加 Handler
if not logger.handlers:
    # 写入文件
    file_handler = logging.FileHandler("logs/app.log", encoding="utf-8")

    # 日志格式
    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)

    # 建立关系
    logger.addHandler(file_handler)

# 伪代码（帮助理解）logging.basicConfig(...)作用
# logger = logging.getLogger()

# stream_handler = logging.StreamHandler()

# formatter = logging.Formatter(...)

# stream_handler.setFormatter(formatter)

# logger.addHandler(stream_handler)
