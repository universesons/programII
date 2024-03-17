import json

with open("../data/data.json", "r", encoding='utf-8') as f:
    datas = json.load(f)

for data in datas:
    print(f"instruction:\n{data['instruction']}")
    print(f"input:\n{data['input']}")
    print(f"output:\n{data['output']}")
    data['score'] = int(input("score?(0~5)"))

with open('../data/data.json', 'w', encoding='utf-8') as f:
    json.dump(datas, f, indent=4, ensure_ascii=False)