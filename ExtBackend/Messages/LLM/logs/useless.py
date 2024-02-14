from zhipuai import ZhipuAI,ZhipuAIError
import os
import logging
import json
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



import re

def format_to_dict(input_str):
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


if __name__ == "__main__":
    # api_key = os.getenv("ZHIPU_KEY")
    # res = Chat_with_GLM4(api_key=api_key,user_input="你好")
    # print('+'*110)
    # print(res[0])
    # print('+'*110)
    # print(type(res[0]))
    # print('+'*110)
    # print(res[0].model_dump_json())
    # print('+'*110)
    # print(type(res[0].model_dump_json()))
    # print('+'*110)
    # print(json.loads(res[0].model_dump_json()))
    # print('+'*110)
    # print(type(json.loads(res[0].model_dump_json())))
    # print('+'*110)
    # print(json.loads(res[0].model_dump_json())['content'])
    ans = format_to_dict('题目: 已知函数f(x)是定义域为实数集R的奇函数，且在区间(-∞, +∞)上单调递增。若复合函数f[g(x)]的定义域为[-2, 2]，则以下哪个结论是正确的？\n\n选项:\nA: 函数g(x)的值域为[-2, 2]\nB: 函数g(x)的值域为[-1, 1]\nC: 函数g(x)在区间[-2, 2]上单调递增\nD: 函数g(x)在区间[-2, 2]上单调递减\n\n答案: A\n\n解析: 由题意知，f(x)是奇函数，所以f(-x)=-f(x)。因为f(x)在整个定义域上单调递增，由复合函数的单调性“同增异减”原则，g(x)在定义域内的单调性应与f[g(x)]的单调性相同。又因为f[g(x)]的定义域为[-2, 2]，根据复合函数定义域的求法，可以得出g(x)的值域为[-2, 2]。所以选项A正确。由于题目没有提供g(x)的具体形式，无法判断g(x)在区间[-2, 2]上的单调性，因此选项C和D都不能确定。选项B与由定义域推出的g(x)的值域不符，故也不正确。')
    print('+'*110)
    print(ans['stem'])
    print('+'*110)
    print(ans['answer'])
    print('+'*110)
    print(ans['analysis'])