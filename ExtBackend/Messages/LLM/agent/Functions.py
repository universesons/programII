import json

def parse_function_call(client, tools, model_response, messages):
    # 处理函数调用结果，根据模型返回参数，调用对应的函数。
    # 调用函数返回结果后构造tool message，再次调用模型，将函数结果输入模型
    # 模型会将函数调用结果以自然语言格式返回给用户。
    if model_response.choices[0].message.tool_calls:
        tool_call = model_response.choices[0].message.tool_calls[0]
        args = tool_call.function.arguments
        function_result = {}
        if tool_call.function.name == "python":
            function_result = python_inter(**json.loads(args))
        messages.append({
            "role": "tool",
            "content": f"{json.dumps(function_result)}",
            "tool_call_id":tool_call.id
        })
        response = client.chat.completions.create(
            model="glm-4-flash-250414",  # 填写需要调用的模型名称
            messages=messages,
            tools=tools,
        )
        print(response.choices[0].message)
        messages.append(response.choices[0].message.model_dump())


import io
import sys

def python_inter(py_code:str, g:dict=globals()):
    # 核心在评估函数eval()
    global_vars_before = set(g.keys())
    output = io.StringIO()  # 创建一个StringIO对象来保存输出
    sys.stdout = output  # 重定向标准输出到StringIO对象
    try:
        exec(py_code, g)
    except Exception as e:
        sys.stdout = sys.__stdout__  # 恢复标准输出
        return {"state" : "error",
                "content" : f"{e}",
                "output" : output.getvalue()}  # 返回执行的输出

    sys.stdout = sys.__stdout__  # 恢复标准输出
    global_vars_after = set(g.keys())
    new_vars = global_vars_after - global_vars_before
    # 若有新变量产生
    if new_vars:
        result = {var: g[var] for var in new_vars}
        return {"state" : "success",
                "content" : str(result),
                "output" : output.getvalue()}  # 返回执行的输出
    # 若没有新变量产生，则可能是需要直接运行结果，也可能是代码执行过程中抛出异常
    else:
        try:
            # 若当前是需要直接输出，则返回最终执行结果
            return {"state" : "success",
                    "content" : str(eval(py_code, g)),
                    "output" : output.getvalue()}  # 返回执行的输出
        except Exception as e:
            try:
                exec(py_code, g)
                return {"state" : "success",
                        "content" : "代码成功执行",
                        "output" : output.getvalue()}  # 返回执行的输出
            except Exception as e:
                pass
            return {"state" : "error",
                    "content" : f"{e}",
                    "output" : output.getvalue()}  # 返回执行的输出
