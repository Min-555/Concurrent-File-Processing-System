import logging
import os
from datetime import datetime

def setup_logger(log_dir="./logs", log_level="INFO"):
    """
    配置全局日志系统
    """
    # 如果日志目录不存在，自动创建
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    # 构造日志文件名：app_20231027.log
    log_filename = f"app_{datetime.now().strftime('%Y%m%d')}.log"
    log_path = os.path.join(log_dir, log_filename)

    # 定义日志格式：时间 - 线程ID - 级别 - 信息
    log_format = "%(asctime)s [%(levelname)s] (Thread-%(thread)d) %(message)s"
    
    # 获取根日志记录器
    logger = logging.getLogger()
    logger.setLevel(log_level.upper())

    # 1. 建立文件处理器（写到磁盘）
    file_handler = logging.FileHandler(log_path, encoding='utf-8')
    file_handler.setFormatter(logging.Formatter(log_format))

    # 2. 建立流处理器（打印到屏幕）
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(logging.Formatter(log_format))

    # 避免重复添加 Handler
    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger