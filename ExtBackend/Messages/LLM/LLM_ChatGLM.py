from zhipuai import ZhipuAI,ZhipuAIError
import os
import logging
from .embeddings.query_chatglm import query_using_chatglm
import json
import re
from .less_prompt_engineering import choicequestion
from .CoT_prompt_engineering import choicequestion_zero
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
            tools=[{
                "type": "retrieval",
                "retrieval":{
                    "knowledge_id":1763579903737024512##python知识库ID编号
                }
            }]
        )
    except ZhipuAIError as e:
        logging.error(f"Error occurred: {e}")
        return None

    assistant_message = response.choices[0].message
    messages.append({"role": "assistant", "content": assistant_message})

    logging.info(f"User message: {user_input}")
    logging.info(f"Assistant message: {assistant_message}")

    return assistant_message, messages

#instruction页面所使用的对话机器人
def Chat_with_GLM4_to_instruction(api_key:str,chunk=None):
    # client = ZhipuAI(api_key=api_key)  
    # messages = previous_messages if previous_messages else []
    # messages.append({"role": "user", "content": user_input})

    prompt_template = f'''            
    '<指令>请根据如下片段回答相关问题,若如下片段不为空，则将原片段内容总结即可，不需要回答原片段的内容。在介绍身份时，你的身份是项目小助手,而不是小智或智谱清言除此之外，若如下片段为空，你需要自行推理或解决问题，而不是回答原片段为空后拒绝解决</指令>\n'
    <片段>{chunk}</片段>'''
    modelResponse = Chat_with_GLM4(api_key=api_key,user_input=prompt_template)

    return modelResponse

def GenerateChoiceQuestion(chunk):
    api_key = os.getenv("ZHIPU_KEY")
    prompt_template =choicequestion(chunk)
    modelResponse = Chat_with_GLM4(api_key=api_key,user_input=prompt_template)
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
<<<<<<< HEAD
    '<指令>请根据{chunk}的主要知识点，生成一道编程练习题，使用语言为python语言。若选取片段为'null',请说 “题目选取范围有误，请重新选取:)”，'
            '生成内容请使用中文，生成题目为代码类型题目，要求给出解析的时候前往文档搜索依据文档给出，并列出相关文档名，并且输出格式要求如下(其中"x"表示任意字符,"..."表示长度不限,"_"表示被挖空位置)：。 </指令>\n'
            <格式>:
            题目:xxx...
            代码:xxx_xxx...
            答案:xxx...
=======
    '<指令>请根据选取片段的主要知识点，生成一道编程练习题，使用语言为Python语言,限定Python版本为3.9。若选取片段为'null',请说 “题目选取范围有误，请重新选取:)”，'
            '生成内容请使用中文，生成题目为代码补全类型题目，并且输出格式要求如下(其中"x"表示任意字符,"..."表示长度不限,"<input>"表示被挖空位置)：。 </指令>\n'
            <格式>:
            题目:xxx...
            代码:xxx<input>xxx...
            答案:第一处:xxx\n第二处:xxx\n...
>>>>>>> d3eeb955ec79da73bab0d61958fb8e34ccd32d1d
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
            题目:xxx_xxx_...
            答案:第一处:xxx\n第二处:xxx\n...
            解析:xxx...
            </格式>
    <片段>{chunk}</片段>'''
    modelResponse = Chat_with_GLM4(api_key=api_key,user_input=prompt_template)
    return modelResponse

def GenerateSolution():
    #生成答案
    pass

def CountingAndVotes():
    #投票选择
    pass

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
    pass
if __name__ == "__main__":
    ans = Chat_with_GLM4(api_key=api_key,user_input="你好")
    print(ans)
    print(type(ans))
    # GenerateChoiceQuestion("sssssss")