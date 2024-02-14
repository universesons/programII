import spacy
import numpy as np
import faiss
import pickle
import json
import os
from zhipuai import ZhipuAI

'''发送选取片段，返回匹配片段'''
def sendUserContent(userContent:str):
    matchedContent = []
    threshold = 1  # 设定阈值
    zhipu_key = os.getenv("ZHIPU_KEY")
    id_to_text = {}
    client = ZhipuAI(api_key=zhipu_key)
    index = faiss.read_index('D:\\myFirstExtension\\EduExtension-HIT\\ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\function.index')
    with open('D:\\myFirstExtension\\EduExtension-HIT\\ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\function.pkl', 'rb') as f:
        id_to_text = pickle.load(f)
    query = userContent
    response = client.embeddings.create(
        model="embedding-2", 
        input=query,
    )
    query_vector = np.array(json.loads(response.model_dump_json())['data'][0]['embedding']).reshape(1, -1)

    D, I = index.search(query_vector, k=2)
    print(D[0][0])
    if D[0][0] > threshold:
        matchedContent.append("null")
    else:
        for i in I[0]:
            matchedContent.append(id_to_text[i])
    return matchedContent

if __name__ == "__main__":
    print(sendUserContent("勾股定理"))