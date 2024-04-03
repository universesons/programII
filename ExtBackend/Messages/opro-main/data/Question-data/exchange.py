import json

# 假设您的JSON数据存储在一个名为data.json的文件中
with open('E:\\COLLEGE\\EduExtension-GLM\\opro-main\\data\\Question-data\\judgements.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

# 遍历JSON数据中的每个对象
for item in data:
    # 在每个input字段的末尾添加字符串
    item['input'] += "依据此内容用中文出一道判断题"

# 将修改后的数据写回文件
with open('E:\\COLLEGE\\EduExtension-GLM\\opro-main\\data\\Question-data\\judgements.json', 'w', encoding='utf-8') as file:
    json.dump(data, file, ensure_ascii=False, indent=4)

print("文件已更新。")