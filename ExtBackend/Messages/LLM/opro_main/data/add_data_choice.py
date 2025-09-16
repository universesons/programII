##本文件将用户觉得满意的生成加入data中执行下一次迭代
import json

def add_dictionary_to_json(file_path, new_dict):
    """
    将一个字典添加到指定的JSON文件中。

    参数:
    file_path (str): JSON文件的路径。
    new_dict (dict): 要添加的字典，应包含键 'input' 和 'output'。
    """
    # 读取现有的JSON文件
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
    
    # 确保new_dict包含'input'和'output'键
    if 'input' in new_dict and 'output' in new_dict:
        # 将新字典添加到数据列表中
        data.append(new_dict)
    else:
        raise ValueError("The dictionary must contain 'input' and 'output' keys.")
    
    # 将更新后的数据写回文件
    with open(file_path, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)