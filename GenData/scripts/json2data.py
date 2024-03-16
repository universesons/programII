import json

def json2data(json_file):
    with open(json_file, 'r') as f:
        data = json.load(f)
    labels = []
    texts = []
    for d in data:
        labels.append(d['score']) 
        texts.append(f'instruction:\n{d["instruction"]}\ninput:\n{d["input"]}\noutput:\n{d["output"]}') 
    data = {'label': labels, 'text': texts}
    return data