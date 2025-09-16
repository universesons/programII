from Functions import *
from ToolsConfig import tools
from zhipuai import ZhipuAI
import os

api_key_ = os.getenv("ZHIPU_KEY")
client = ZhipuAI(api_key=api_key_)

# 正确python代码
messages = []
messages.append({"role": "system", "content": "不要假设或猜测传入函数的参数值。如果用户的描述不明确，请要求用户提供必要信息"})
messages.append({"role": "user", "content": "请帮我运行以下python代码，看看结果是什么，并解释其原因：\nprint('hello world')"})

response = client.chat.completions.create(
    model="glm-4-flash-250414",  # 填写需要调用的模型名称
    messages=messages,
    tools=tools,
)

print("正确代码调用参数：")
print(response.choices[0].message)
messages.append(response.choices[0].message.model_dump())
parse_function_call(client, tools, response, messages)

# 错误python代码
messages = []
messages.append({"role": "system", "content": "不要假设或猜测传入函数的参数值。如果用户的描述不明确，请要求用户提供必要信息"})
messages.append({"role": "user", "content": "请帮我运行以下python代码，看看结果是什么，并解释其原因：\nprin('hello world')"})

response = client.chat.completions.create(
    model="glm-4-flash-250414",  # 填写需要调用的模型名称
    messages=messages,
    tools=tools,
)

print("错误代码调用参数：")
print(response.choices[0].message)
messages.append(response.choices[0].message.model_dump())
parse_function_call(client, tools, response, messages)