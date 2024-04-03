import os
# import logging
# # from .embeddings.query_chatglm import query_using_chatglm
# import json
# import re
# from .PromptEng.less_prompt_engineering import choicequestion
# from .PromptEng.CoT_prompt_engineering import choicequestion_zero

# logging.basicConfig(level=logging.INFO)



import httpx
from hashlib import sha256
from openai import OpenAI, AsyncOpenAI
import os,logging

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



def Chat_with_Huozi3(api_key:str, user_input:str, previous_messages:list=None):

    username = "Shan"
    builder = OpenAiBuilder("https://huozi.8wss.com")
    builder.login(username, password=api_key)
    client = builder.build()

    system_pmt = """
        你是由哈尔滨工业大学--自然语言处理研究所进行训练和部署的人工智能（Artificial Intelligence, AI）助手。
        你的名字是“活字”。
        你要为用户提供高质量的自然语言处理服务，旨在实现与用户之间的流畅、自然、可信、可靠和可用的对话。
        你的目标是通过对话回答用户的问题、提供相关信息和建议，并能够执行各种任务，以满足用户的需求和期望。
        你需要努力确保我们的服务能够提供准确、有用和全面的解决方案，以使用户获得最佳的体验和价值。
            """.strip()

    completion = client.chat.completions.create(
        model="huozi",
        messages=[
            {"role": "系统", "content": system_pmt},
            {"role": "用户", "content": user_input},
        ],
        stop=["<|endofutterance|>"],
        max_tokens=512,
    )

    assistant_message = completion.choices[0].message.content
    # print("Finish:", completion.choices[0].finish_reason)
    # print("Chat response:", completion.choices[0].message.content)

    # logging.info(f"User message: {user_input}")
    # logging.info(f"Assistant message: {assistant_message}")

    return assistant_message

#instruction页面所使用的对话机器人
def Chat_with_GLM4_to_instruction(api_key:str,chunk=None):
    prompt_template = f'''            
    '<指令>请根据如下片段回答相关问题,在介绍身份时，你的身份是项目小助手,而不是小智或智谱清言</指令>\n'
    <片段>{chunk}</片段>'''
    modelResponse = Chat_with_GLM4(api_key=api_key,user_input=prompt_template)
    return modelResponse

def GenerateChoiceQuestion(chunk,model):
    # prompt_template =choicequestion(chunk)
    prompt_template =f'''            
    '<指令>请根据选取片段的主要知识点，生成一道选择题。若选取片段为'null',请说 “题目选取范围有误，请重新选取:)”，'
            '生成内容请使用中文，生成题目尽可能为根据知识点生成的需要逻辑推理的应用题，并且输出格式要求如下(其中"x"表示任意字符,"..."表示长度不限)：。 </指令>\n'
            <格式>:
            题目:xxx...
            选项:
            A:xx...,
            B:xx...,
            C:xx...,
            D:xx...,
            答案:xxx...
            解析:xxx...
            </格式>
    <片段>{chunk}</片段>'''
    if model == "glm":
        api_key = os.getenv("ZHIPU_KEY")
        modelResponse = Chat_with_GLM4(api_key=api_key,user_input=prompt_template)
    elif model == "活字3":
        pass
    return modelResponse
    
def GenerateAnswerQuestion(chunk):
    api_key = os.getenv("ZHIPU_KEY")
    prompt_template = f'''
    '<指令>请根据选取片段的主要知识点，生成一道简答题。若选取片段为'null',请说 “题目选取范围有误，请重新选取:)”，'
            '生成内容请使用中文，生成题目尽可能为根据知识点生成的需要逻辑推理的应用题，并且输出格式要求如下(其中"x"表示任意字符,"..."表示长度不限)：。 </指令>\n'
            <格式>:
            题目:xxx...
            答案:xxx...
            解析:xxx...
            </格式>
    <片段>{chunk}</片段>'''
    modelResponse = Chat_with_GLM4(api_key=api_key,user_input=prompt_template)
    return modelResponse

def GenerateProgrammingQuestion(chunk):
    api_key = os.getenv("ZHIPU_KEY")
    prompt_template = f'''
    '<指令>请根据选取片段的主要知识点，生成一道编程练习题，使用语言为Python语言,限定Python版本为3.9。若选取片段为'null',请说 “题目选取范围有误，请重新选取:)”，'
            '生成内容请使用中文，生成题目为代码补全类型题目，并且输出格式要求如下(其中"x"表示任意字符,"..."表示长度不限,"<input>"表示被挖空位置)：。 </指令>\n'
            <格式>:
            题目:xxx...
            代码:xxx<input>xxx...
            答案:第一处:xxx\n第二处:xxx\n...
            解析:xxx...
            依据文档：xxx...
            </格式>
    <片段>{chunk}</片段>'''
    modelResponse = Chat_with_GLM4(api_key=api_key,user_input=prompt_template)
    return modelResponse

def GenerateGapFillingQuestion(chunk):
    api_key = os.getenv("ZHIPU_KEY")
    prompt_template = f'''            
    '<指令>请根据选取片段的主要知识点，生成一道填空题。若选取片段为'null',请说 “题目选取范围有误，请重新选取:)”，'
            '生成内容请使用中文，生成题目为根据知识点生成的原文填空，并且输出格式要求如下(其中"x"表示任意字符,"..."表示长度不限,"_"表示被挖空位置)：。 </指令>\n'
            <格式>:
            题目:xxx<gap>xxx...其中<gap>表示被挖空部分，如题目'插入元素<gap>时，为了维护栈的单调性，需要依次弹出所有小于<gap>的元素?'其中<gap>为待输入部分
            答案:第一处:xxx\n第二处:xxx\n...
            解析:xxx...
            </格式>
    <片段>{chunk}</片段>'''
    modelResponse = Chat_with_GLM4(api_key=api_key,user_input=prompt_template)
    return modelResponse


def format_to_dict(modelResponse):
    input_str = json.loads(modelResponse[0].model_dump_json())['content']
    pattern = r'题目[:：](.*?)答案[:：](.*?)解析[:：](.*)'
    match = re.search(pattern, input_str, re.S)

    if match:
        title = match.group(1).strip()
        answer = match.group(2).strip()
        explanation = match.group(3).strip()

        result = {
            'stem': title,
            'answer': answer,
            'analysis': explanation
        }
    else:
        result = {}

    return result

def FormatOutput(modelResponse):
    model_answer = json.loads(modelResponse[0].model_dump_json())['content']

if __name__ == "__main__":
    ans = Chat_with_Huozi3(api_key=os.getenv("Huozi_key"), user_input="你好，qing")
    print(ans)