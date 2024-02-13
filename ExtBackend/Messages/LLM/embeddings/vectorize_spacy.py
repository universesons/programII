import spacy
import numpy as np
import faiss
import pickle
from langchain import text_splitter
import json

nlp = spacy.load('en_core_web_md')

id_to_text = {}

d = 300  # spacy决定的向量化之后的维度
index = faiss.IndexFlatL2(d)  # 创建一个L2距离索引
from langchain.text_splitter import CharacterTextSplitter
text_splitter = CharacterTextSplitter(        
    separator = "",
    chunk_size = 500,
    chunk_overlap  = 10,
    length_function = len,
)
with open("ExtBackend\\Messages\\LLM\\knowledge_base\\raw_content\\test.html", "r") as f:
    Text = f.read() 
    texts = text_splitter.create_documents([Text])

    for i, text in enumerate(texts):
        doc = nlp(text.json())
        index.add(np.array([doc.vector]))  # 将文本向量添加到索引
        id_to_text[i] = json.loads(text.json())['page_content']  # 将文本和ID关联起来
    # 保存索引
    faiss.write_index(index, "ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\vector2.index")

    # 保存映射
    with open("ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\id_to_text2.pkl", 'wb') as f:
        pickle.dump(id_to_text, f)