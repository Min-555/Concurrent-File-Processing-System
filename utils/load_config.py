import yaml
import os

def load_config(config_path="confi.yaml"):
    """
    读取 YAML 配置文件。
    如果文件不存在，抛出异常或返回默认值。
    """
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"找不到配置文件: {config_path}")

    with open(config_path, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
    
    return config

if __name__ == "__main__":
    conf = load_config()
    print(f"输入目录是: {conf['paths']['input_dir']}")