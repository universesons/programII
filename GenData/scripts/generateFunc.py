from zhipuai import ZhipuAI, ZhipuAIError
import os, logging

api_key = "af081be5402489a8eb0c446bd7e619db.Tv6CKlr3MiAlVE5f"

client = ZhipuAI(api_key=api_key)

def getInstructionIO(instruction:str, input:str):
    instios = getInstructionIOs(instruction, input)
    if instios is None:
        return None
    print(instios)
    cnt = 0
    for i in instios:
        cnt+=1
        print(cnt)
    print("+"*100)
    print(cnt)
    instios["output"] = str(instios["output"][0].message.content)
    return instios

def getInstructionIOs(instruction:str, input:str):
    prompt_template = f'''
    <指令>{instruction}</指令>\n
    <输入>{input}</输入>
    '''
    messages = [{"role": "user", "content": prompt_template}]

    try:
        response = client.chat.completions.create(
            model="glm-4-flash-250414", 
            messages=messages,
        )
    except ZhipuAIError as e:
        logging.error(f"Error occurred: {e}")
        return None

    assistant_message = response.choices

    instios = {"instruction": instruction, "input": input, "output": assistant_message}

    return instios
