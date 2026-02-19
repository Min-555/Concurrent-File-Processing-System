import logging
from utils.load_config import load_config
from utils.logger import setup_logger
import argparse

def parse_args():
    # 1. 创建解析器对象
    parser = argparse.ArgumentParser(description="并发文件处理系统 (CFPS)")

    # 2. 添加参数
    # --config 是参数名, default 是默认值, help 是帮助信息
    parser.add_argument(
        "--config", 
        type=str, 
        default="config.yaml", 
        help="指定配置文件的路径 (默认: config.yaml)"
    )

    # 3. 解析参数
    return parser.parse_args()

def main():
    try:
        # 1. 加载配置
        args = parse_args()
        config = load_config(args.config)
        
        # 2. 初始化日志 (从配置中读取路径和级别)
        log_dir = config['paths']['log_dir']
        log_level = config['settings']['log_level']
        logger = setup_logger(log_dir, log_level)
        
        logger.info("--- 并发文件处理系统启动 ---")
        logger.info(f"读取到配置: {config}")
        
        # 3. 接下来我们要做的 (Todo)
        # files = load_files(config['paths']['input_dir'])
        # results = thread_manager(files, ...)
        
    except Exception as e:
        # 这里的 print 是为了防止 logger 还没初始化成功就报错
        print(f"系统启动失败: {e}")

if __name__ == "__main__":
    main()