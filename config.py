import os
from dotenv import load_dotenv
load_dotenv()

# 设置环境变量
os.environ["OPENAI_API_KEY"] = os.getenv("MOONSHOT_API_KEY")
os.environ["OPENAI_BASE_URL"] = "https://api.moonshot.cn/v1"

# 使用 moonshot-v1-8k 模型
LLM_CONFIG = {
    "model": "moonshot-v1-8k",
    "temperature": 0.2,
}

OUTPUT_DIR = "outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)