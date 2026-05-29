# tool.py
import os
from openai import OpenAI
from dotenv import load_dotenv, find_dotenv

# 读取 .env 文件中的 API Key 到环境变量
def get_deepseek_key():
    _ = load_dotenv(find_dotenv())
    return os.environ['DEEPSEEK_API_KEY']

# 创建客户端
client = OpenAI(
    api_key=get_deepseek_key(),
    base_url="https://api.deepseek.com"
)

# 关键：get_completion 函数
def get_completion(prompt, model="deepseek-chat"):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=500
    )
    return response.choices[0].message.content