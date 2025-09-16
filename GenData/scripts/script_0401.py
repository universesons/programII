import csv
from zhipuai import ZhipuAI
import os
import logging
import random

import httpx
from hashlib import sha256
from openai import OpenAI, AsyncOpenAI


class OpenAiBuilder:
    username = None
    password = None

    def __init__(self, base_url):
        self.base_url = base_url
        self.cookies = None

    def login(self, username, password=None, password_path=None):
        if password_path:
            with open(password_path, "r") as f:
                password = f.read().strip()
        password = sha256(password.encode('utf-8')).hexdigest()
        assert password, "password or password_path must be provided"

        login = httpx.post(f"{self.base_url}/api/login", json={"name": username, "password_hash": password})
        if login.status_code != 200:
            raise Exception(f"Failed to login: {login.text}")
        self.cookies = {key: value for key, value in login.cookies.items()}

    def build(self) -> OpenAI:
        http_client = httpx.Client(cookies=self.cookies)
        client = OpenAI(
            base_url=f"{self.base_url}/api/v1",
            api_key="token-abc123",
            http_client=http_client
        )

        return client

    def build_async(self) -> AsyncOpenAI:
        http_client = httpx.AsyncClient(cookies=self.cookies)
        client = AsyncOpenAI(
            base_url=f"{self.base_url}/api/v1",
            api_key="token-abc123",
            http_client=http_client
        )
        return client
    

if __name__ == '__main__':
    username = "Shan"
    password_path = "password.txt"
    builder = OpenAiBuilder("https://huozi.8wss.com")
    builder.login(username, password_path=password_path)
    client = builder.build()

    system_pmt = """
你是由哈尔滨工业大学--自然语言处理研究所进行训练和部署的人工智能（Artificial Intelligence, AI）助手。
你的名字是“活字”。
你要为用户提供高质量的自然语言处理服务，旨在实现与用户之间的流畅、自然、可信、可靠和可用的对话。
你的目标是通过对话回答用户的问题、提供相关信息和建议，并能够执行各种任务，以满足用户的需求和期望。
你需要努力确保我们的服务能够提供准确、有用和全面的解决方案，以使用户获得最佳的体验和价值。
    """.strip()
    options = ['A', 'B', 'C', 'D']
    # 用于存储用户答案的列表
    human_answers = []
    model_answers=[]
    completion = client.chat.completions.create(
        model="huozi",
        messages=[
            {"role": "系统", "content": system_pmt},
            {"role": "用户", "content": "请你用python写一段快速排序的代码。"},
        ],
        stop=["<|endofutterance|>"],
        max_tokens=512,
    )
    # 打开CSV文件并读取内容
    with open("E:\\COLLEGE\\EduExtension-GLM\\Benchmark-dataset2\\ceval-exam\\dev\\civil_servant_dev_xxx.csv", 'r+', encoding='utf-8') as f:
        datas = csv.DictReader(f)  # 使用DictReader来读取CSV文件内容

        for data in datas:
            question = data['question']
            option_A=data['A']
            option_B=data['B']
            option_C=data['C']
            option_D=data['D']
            print("题目："+question)
            print("选项A："+option_A)
            print("选项B："+option_B)
            print("选项C："+option_C)
            print("选项D："+option_D)
            # 获取用户答案
            while True:
                print("请输入你的答案 (A/B/C/D):")
                input_answer = random.choice(options).strip().upper()
                print(input_answer)
                if input_answer in ['A', 'B', 'C', 'D']:
                    break
                else:
                    print("输入的选项不在合法范围内，请重新输入！")
            
            # 将用户答案添加到数据字典中
            data['human_answer'] = input_answer
            #获取模型的答案
            response=client.chat.completions.create(
                model="glm-4-flash-250414",
                messages=[
                    {"role":"user","content":"题目："+question+"A："+option_A+"B："+option_B+"C："+option_C+"D："+option_D+"。请你给出这道选择题的答案，直接给出你最后选择的选项A/B/C/D即可,不需要给出解释,也不需要复述选项"}
                ]
            )
            print(response.choices[0].message.content)
            data["model_answer"]=response.choices[0].message.content
            human_answers.append(data)

    # 在文件内容处理完毕后，重新打开文件进行写入操作
    with open("E:\\COLLEGE\\EduExtension-GLM\\Benchmark-dataset2\\ceval-exam\\dev\\civil_servant_dev_xxx.csv", 'w', encoding='utf-8', newline='') as fp:
        writer = csv.DictWriter(fp, fieldnames=datas.fieldnames + ['human_answer']+["model_answer"])
        writer.writeheader()  # 写入标题行
        writer.writerows(human_answers)  # 写入用户答案
        print("你的答案已保存！")












