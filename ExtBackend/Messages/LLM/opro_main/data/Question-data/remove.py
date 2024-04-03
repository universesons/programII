import json

# 假设您的JSON数据存储在一个名为data.json的文件中
with open('E:\\COLLEGE\\EduExtension-GLM\\opro-main\\data\\Question-data\\selections.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

# 定义要删除的特定字符串
specific_string = "台湾"

# 遍历JSON数据中的每个对象
for item in data:
    # 检查input字段是否包含特定字符串
    if specific_string in item['input']:
        # 如果包含，则删除该元素
        data.remove(item)
    if specific_string in item['output']:
        # 如果包含，则删除该元素
        data.remove(item)

# 将修改后的数据写回文件
with open('E:\\COLLEGE\\EduExtension-GLM\\opro-main\\data\\Question-data\\selections.json', 'w', encoding='utf-8') as file:
    json.dump(data, file, ensure_ascii=False, indent=4)

print("文件已更新。")