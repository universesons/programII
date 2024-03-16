import json
import random
from tqdm import tqdm
from generateFunc import getInstructionIO

data_scale = 2000
train_path = '../data/wikipidia/train.json'
val_path = '../data/wikipidia/validation.json'
instruct_path = '../data/raw/instructions.json'

output_path = '../data/'
output_path_train = output_path + 'train.json'
output_path_val = output_path + 'val.json'

question_type = ["选择题", "填空题", "解答题", "判断题", "编程题"]
train_num = int(data_scale * 0.8)
val_num = data_scale - train_num

instructions = json.load(open(instruct_path, 'r', encoding="utf-8"))
trains = json.load(open(train_path, 'r', encoding="utf-8"))
vals = json.load(open(val_path, 'r', encoding="utf-8"))

train_data = []
val_data = []

for i in tqdm(range(train_num)):
    data = {}
    data["instruction"] = instructions[random.choice(question_type)]
    data["input"] = random.choice(trains)["content"]
    data["output"] = getInstructionIO(data["instruction"], data["input"])["output"]
    data["score"] = 0
    train_data.append(data)

for i in tqdm(range(val_num)):
    data = {}
    data["instruction"] = instructions[random.choice(question_type)]
    data["input"] = random.choice(vals)["content"]
    data["output"] = getInstructionIO(data["instruction"], data["input"])["output"]
    data["score"] = 0
    val_data.append(data)

with open(output_path_train, 'w') as f:
    json.dump(train_data, f, ensure_ascii=False, indent=4)

with open(output_path_val, 'w') as f:
    json.dump(val_data, f, ensure_ascii=False, indent=4)