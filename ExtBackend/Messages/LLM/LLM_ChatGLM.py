from zhipuai import ZhipuAI,ZhipuAIError
import os
import logging
from .embeddings.query_chatglm import query_using_chatglm
import json
import re
from .opro_main.opro.run_script import main
from .opro_main.data.add_data_choice import add_dictionary_to_json
api_key = os.getenv("ZHIPU_KEY")
logging.basicConfig(level=logging.INFO)
##输入str转换为字典加入opro——data中
def add_dict_to_data(input_str,output_str):
    new_dict = {"input": input_str,"output":output_str}
    return new_dict
##得到路径
def get_choice_data_file_path():
    return os.path.join(os.path.dirname(__file__), 'opro_main', 'data', 'Question_data','selections.json')
def get_fillinggap_data_file_path():
    return os.path.join(os.path.dirname(__file__), 'opro_main', 'data', 'Question_data','selections.json')
def get_programming_data_file_path():
    return os.path.join(os.path.dirname(__file__), 'opro_main', 'data', 'Question_data','selections.json')
def get_answer_data_file_path():
    return os.path.join(os.path.dirname(__file__), 'opro_main', 'data', 'Question_data','selections.json')
##如果用户觉得好，就调用这个函数
def add_choice_data(chunk,modelResponse):
    new_dict=add_dict_to_data(chunk+",依据上述内容出一道选择题",format_to_dict_glm(modelResponse)['stem']+format_to_dict_glm(modelResponse)['answer']+format_to_dict_glm(modelResponse)['analysis'])
    selection_file_path = get_choice_data_file_path()
    # print(selection_file_path)
    add_dictionary_to_json(selection_file_path, new_dict)
def Chat_with_GLM4(api_key:str, user_input:str, previous_messages:list=None):
    client = ZhipuAI(api_key=api_key)  
    messages = previous_messages if previous_messages else []
    messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model="glm-4-flash-250414", 
            messages=messages,
            tools=[{
                "type": "retrieval",
                "retrieval":{
                    "knowledge_id":1763579903737024512 #python知识库ID编号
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
    prompt_template = f'''            
    '<指令>请根据如下片段回答相关问题,在介绍身份时，你的身份是项目小助手,而不是小智或智谱清言</指令>\n'
    <片段>{chunk}</片段>'''
    modelResponse = Chat_with_GLM4(api_key=api_key,user_input=prompt_template)
    return modelResponse

def GenerateChoiceQuestion(chunk):
    api_key = os.getenv("ZHIPU_KEY")
    print("================================")
    print(chunk)
    prompt_template = main()+f"上面是一些你可以借鉴的知识点和示例，你要依据下面内容{chunk}出题，题目内容一定不可以和示例样本相关："+chunk+'''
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
    '''
    modelResponse = Chat_with_GLM4(api_key=api_key,user_input=prompt_template)
    add_choice_data(chunk, modelResponse)
    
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
            '生成内容请使用中文，生成题目为代码补全类型题目，并且输出格式要求如下(其中"x"表示任意字符,"..."表示长度不限,"<input>"表示需要填空位置)：。 </指令>\n'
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
    '<特殊要求>由于填空部分需要使用正则表达式解析，因此请使用“@@”符号来代替，不要使用其他任何符号，否则会导致解析错误</特殊要求>
    <指令>请根据选取片段的主要知识点，生成一道填空题。若选取片段为'null',请说 “题目选取范围有误，请重新选取:)”，'
            '生成内容请使用中文，生成题目为根据知识点生成的原文填空，填空部分使用符号@@标记使得可以使用正则表达式解析，并且输出格式要求如下(其中"x"表示任意字符,"..."表示长度不限,"_"表示需要填空位置)：。 </指令>\n'
            <格式>:
            题目:xxx“@@”xxx...其中“@@”表示需要填空部分，
            需要填空部分代替符号:“@@”，不要有任何其它符号(不包括引号)，尤其是禁止使用"_"代替需要填空部分
            答案:第一处:xxx\n第二处:xxx\n...
            解析:xxx...
            </格式>
            <参考题目格式1>“插入元素“@@”时，为了维护栈的单调性，需要依次弹出所有小于“@@”的元素?'其中“@@”为待输入部分”</参考题目格式1>
            <参考题目格式2>“在平面上的一个直角三角形中，两个直角边边长的平方加起来等于斜边长的平方，即“@@”'其中“@@”为待输入部分”。</参考题目格式2>
    <片段>{chunk}</片段>'''
    modelResponse = Chat_with_GLM4(api_key=api_key,user_input=prompt_template)
    return modelResponse

def GenerateSolution():
    #生成答案
    pass

def CountingAndVotes():
    #投票选择
    pass

def evaluate_QuestionAnswer_GLM(qStem,user_input,goldReference):
    #评估用户简答题答案
    print("开始分析......")
    api_key = os.getenv("ZHIPU_KEY")
    prompt_template = f'''
        <指令>请根据这个问题的题目、可能的参考答案（不一定正确）对用户的回答做一个评估，首先对用户的回答做出正确与否的评价。如果用户的回答错误，逐步分析用户的回答，指出错误的步骤；如果正确，同样逐步分析用户回答</指令>
        <题目>{qStem}</题目>
        <可能的参考答案>{goldReference}</可能的参考答案>
        <用户回答>{user_input}</用户回答>
    '''
    modelResponse = Chat_with_GLM4(api_key=api_key,user_input=prompt_template)
    return modelResponse

def format_to_dict_glm(modelResponse):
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