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
    # 设置绝对路径
    pkl_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),  f"knowledge_base\\vector_store\\{base_name}.pkl")
    index_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),  f"knowledge_base\\vector_store\\{base_name}.index")

    id_to_text = {}
    client = ZhipuAI(api_key=api_key)

    index = faiss.read_index(index_path)
    print("索引文件打开成功")

    with open(pkl_path, 'rb') as f:
        id_to_text = pickle.load(f)
        print("映射文件打开成功")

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

# if __name__ == "__main__":
#     print(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),  f"knowledge_base\\vector_store\\"".index"))