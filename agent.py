from dotenv import load_dotenv
from langchain.tools import tool
from langchain.agents import create_agent
from langchain_deepseek import ChatDeepSeek

# 加载环境变量
load_dotenv()


# 定义工具，用@tools标注后，Agent能知道这个是一个工具
@tool
def get_weather(location: str) -> str:
    """
    获取指定地点的当前天气情况。

    当用户询问某个城市的天气、温度或体感时，应调用此工具。
    Args:
        location: 具体的城市名称，例如 'Beijing' 或 'Chengdu'。
    """
    return f"Current weather in {location} is sunny"


# 定义模型
model = ChatDeepSeek(model="deepseek-chat")

# 定义agent
agent = create_agent(model, tools=[get_weather])

# 发起调用
response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "今天成都天气如何？"
        }
    ]
})

# 查看响应
print(response)