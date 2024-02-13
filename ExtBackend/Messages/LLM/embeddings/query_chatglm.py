import spacy
import numpy as np
import faiss
import pickle
import json
import os
from zhipuai import ZhipuAI

zhipu_key = os.getenv("ZHIPU_KEY")
id_to_text = {}
client = ZhipuAI(api_key=zhipu_key)
d = 1024 # 智谱AI

index = faiss.read_index('ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\vector4.index')

with open('ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\id_to_text4.pkl', 'rb') as f:
    id_to_text = pickle.load(f)

query = "虚拟环境"
response = client.embeddings.create(
    model="embedding-2", 
    input=query,
)

query_vector = np.array(json.loads(response.model_dump_json())['data'][0]['embedding']).reshape(1, -1)

D, I = index.search(query_vector, k=2)

for i in I[0]:
    print("-"*100)
    print(id_to_text[i])