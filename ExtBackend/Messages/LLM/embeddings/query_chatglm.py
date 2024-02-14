import spacy
import numpy as np
import faiss
import pickle
import json
import os
from zhipuai import ZhipuAI

'''发送选取片段，返回匹配片段'''
def query_using_chatglm(api_key,base_name,query_sentence:str,query_k,threshold):
    
    query_res = []
    # threshold = threshold  # 设定阈值,测试时候是1

    id_to_text = {}
    client = ZhipuAI(api_key=api_key)

    index = faiss.read_index(f'D:\\myFirstExtension\\EduExtension-HIT\\ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\{base_name}.index')

    with open(f'D:\\myFirstExtension\\EduExtension-HIT\\ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\{base_name}.pkl', 'rb') as f:
        id_to_text = pickle.load(f)

    response = client.embeddings.create(
        model="embedding-2", 
        input=query_sentence,
    )

    query_vector = np.array(json.loads(response.model_dump_json())['data'][0]['embedding']).reshape(1, -1)

    D, I = index.search(query_vector, k=query_k)

    print(D[0][0])

    if D[0][0] > threshold:
        query_res.append("null")
    else:
        for i in I[0]:
            query_res.append(id_to_text[i])

    return query_res

if __name__ == "__main__":
    print(query_using_chatglm("勾股定理"))