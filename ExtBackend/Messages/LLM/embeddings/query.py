import spacy
import numpy as np
import faiss
import pickle
import json
nlp = spacy.load('en_core_web_md')

index = faiss.read_index('ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\vector2.index')

with open('ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\id_to_text2.pkl', 'rb') as f:
    id_to_text = pickle.load(f)

query = "pip install langchain-openai"
query_vector = np.array([nlp(query).vector])

D, I = index.search(query_vector, k=2)

for i in I[0]:
    toJson = json.loads(id_to_text[i])
    print(toJson['page_content'])