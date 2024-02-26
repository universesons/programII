def python_inter(py_code, g='globals()'):
    # 核心在评估函数eval()
    global_vars_before = set(g.keys())
    try:
        exec(py_code, g)
    except Exception as e:
        return f"代码执行时抛出异常:{e}"

    global_vars_after = set(g.keys())
    new_vars = global_vars_after - global_vars_before
    # 若有新变量产生
    if new_vars:
        result = {var: g[var] for var in new_vars}
        return str(result)
    # 若没有新变量产生，则可能是需要直接运行结果，也可能是代码执行过程中抛出异常
    else:
        try:
            # 若当前是需要直接输出，则返回最终执行结果
            return str(eval(py_code, g))
            # 注意，此处前端是否会对非字符串类型进行处理
        except Exception as e:
            try:
                exec(py_code, g)
                return "代码成功执行"
            except Exception as e:
                pass
            return f"代码执行错误:{e}"

python_inter_function_info = {
    'name': 'python_inter',
    'description': '...',
    'parameters': {
        'type': 'object',
        'properties': {
            'py_code': {
                'type': 'string',
                'description': '...'
            },
            'g': {
                'type': 'string',
                'description': '..'
            }
        },
        'required': ['py_code']
    }
}



if __name__ == "__main__":
    python_inter(2+5,globals())