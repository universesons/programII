tools = [
    {
        "type": "function",
        "function": {
            "name": "python",
            "description": "python解释器，输入python代码，返回执行结果，包括可能的报错信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "py_code": {
                        "type": "string",
                        "description": "python代码"
                    },
                    "g": {
                        "type": "object",
                        "description": "可能的全局变量"
                    }
                },
                "required": ["py_code"]
            },
        }
    }
]