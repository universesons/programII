import json
import random
from tqdm import tqdm
from generateFunc import getInstructionIO
import time
from huozi_openai import getInstructionIO_huozi,getInstructionIOs_huozi

def run_code():
    data_scale = 20
    train_path = '../data/wikipidia/train.json'
    val_path = '../data/wikipidia/validation.json'
    instruct_path = '../data/raw/instructions.json'

    time_num = int(time.time())

    output_path = '../data/huozi_data/choices'
    output_path_train = output_path + f'train{time_num}.json'
    output_path_val = output_path + f'val{time_num}.json'

    question_type = ["选择题", "选择题", "选择题", "选择题", "选择题"]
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

    with open(output_path_train, 'w',encoding='utf-8') as f:
        json.dump(train_data, f, ensure_ascii=False, indent=4)

    with open(output_path_val, 'w',encoding='utf-8') as f:
        json.dump(val_data, f, ensure_ascii=False, indent=4)


def run_code_huozi():
    data_scale = 20
    train_path = '../data/wikipidia/train.json'
    val_path = '../data/wikipidia/validation.json'
    instruct_path = '../data/raw/instructions.json'

    time_num = int(time.time())

    output_path = '../data/huozi_data'
    output_path_train = output_path + f'train{time_num}.json'
    output_path_val = output_path + f'val{time_num}.json'

    question_type = ["选择题", "选择题", "选择题", "选择题", "选择题"]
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
        print(data)
        try:
            data["output"] = getInstructionIO_huozi(data["instruction"], data["input"])["output"]
            data["score"] = 0
            train_data.append(data)
        except Exception as e:
            print(f"Error: {e}")
            i-=1
            continue

    for i in tqdm(range(val_num)):
        data = {}
        data["instruction"] = instructions[random.choice(question_type)]
        data["input"] = random.choice(vals)["content"]
        try:
            data["output"] = getInstructionIO_huozi(data["instruction"], data["input"])["output"]
            data["score"] = 0
            val_data.append(data)
        except Exception as e:
            print(f"Error: {e}")
            i-=1
            continue

    with open(output_path_train, 'w',encoding='utf-8') as f:
        json.dump(train_data, f, ensure_ascii=False, indent=4)

    with open(output_path_val, 'w',encoding='utf-8') as f:
        json.dump(val_data, f, ensure_ascii=False, indent=4)

if __name__ == "__main__":
    for i in range(25):
        # run_code()
        run_code_huozi()