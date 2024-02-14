from zhipuai import ZhipuAI,ZhipuAIError
import os
import logging
from .embeddings.query_chatglm import sendUserContent
import json
import re
api_key = os.getenv("ZHIPU_KEY")
logging.basicConfig(level=logging.INFO)

def Chat_with_GLM4(api_key:str, user_input:str, previous_messages=None):
    client = ZhipuAI(api_key=api_key)  
    messages = previous_messages if previous_messages else []
    messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model="glm-4", 
            messages=messages,
        )
    except ZhipuAIError as e:
        logging.error(f"Error occurred: {e}")
        return None

    assistant_message = response.choices[0].message
    messages.append({"role": "assistant", "content": assistant_message})

    logging.info(f"User message: {user_input}")
    logging.info(f"Assistant message: {assistant_message}")

    return assistant_message, messages

'''根据选取片段生成题目
输入为用户选取片段在向量数据库中的文字块
输出为一道题目相关信息的obeject，包括题干，选项，解答，解析
其中解答和解析可以通过多次推理获得正确结果
要求就是生成的题目尽可能细和个性化，同时还要尽可能减少token'''
def GenerateChoiceQuestion(chunk):
    api_key = os.getenv("ZHIPU_KEY")
    prompt_template = f'''            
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
    modelResponse = Chat_with_GLM4(api_key=api_key,user_input=prompt_template)
    return modelResponse
    
    
def GenerateAnswerQuestion():
    #生成简答题
    pass

def GenerateProgrammingQuestion():
    #生成编程题
    pass

def GenerateGapFillingQuestion(self):
    #生成挖空题
    words = jieba.lcut(self.TextMessage)
    return words

def GenerateSolution():
    #生成答案
    pass

def CountingAndVotes():
    #投票选择
    pass

def format_to_dict(modelResponse):
    input_str = json.loads(modelResponse[0].model_dump_json())['content']
    pattern = r'题目:(.*?)答案:(.*?)解析:(.*)'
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
    pass
if __name__ == "__main__":
    ans = Chat_with_GLM4(api_key=api_key,user_input="你好")
    print(ans)
    print(type(ans))
    # GenerateChoiceQuestion("sssssss")