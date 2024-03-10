import json, random, tqdm
from GenerateFunc import getInstructionIO

inputs_path = "inputs.json"
inst_path = "instructions.json"
save_path = "data.json"
qclass = ["选择题", "填空题", "解答题", "判断题", "编程题"] # 题目类型
iclass = ["科普"] # 输入类型
ioilst = [] # 数据列表 |指令|输入|输出|

with open(inputs_path, "r", encoding='utf-8') as f:
    inputs = json.load(f) #字典内部列表

with open(inst_path, "r", encoding='utf-8') as f:
    instrctions = json.load(f) #字典

for i in tqdm.tqdm(range(200)):
    instruction = instrctions[random.choice(qclass)]
    input = random.choice(inputs[random.choice(iclass)])

    ioidic = getInstructionIO(instruction, input)
    ioilst.append(ioidic)

with open(save_path, "w", encoding='utf-8') as f:
    json.dump(ioilst, f, indent=4, ensure_ascii=False)

