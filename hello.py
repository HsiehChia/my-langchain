# 依赖安装：pip install openai python-dotenv  或  uv add openai python-dotenv

import os

from dotenv import load_dotenv
from openai import OpenAI

# 获取环境变量 .env文件
load_dotenv()
DEEPSEEK_API_KEY = os.getenv('DEEPSEEK_API_KEY')
DEEPSEEK_API_URL = os.getenv('DEEPSEEK_API_URL')
DEEPSEEK_MODEL_NAME = os.getenv('DEEPSEEK_MODEL_NAME')

client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url=DEEPSEEK_API_URL
)

response = client.chat.completions.create(
    model=DEEPSEEK_MODEL_NAME,
    messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": "Hello"},
    ],
    stream=False,
    reasoning_effort="high",
    extra_body={"thinking": {"type": "enabled"}}
)

print(response.choices[0].message.content)