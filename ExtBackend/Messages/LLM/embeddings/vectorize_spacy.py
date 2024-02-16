import spacy
import numpy as np
import faiss
import pickle
from langchain import text_splitter
import json

'''对原文本使用spacy本地英文模型进行embedding'''
def vectorize_spacy_en(seperator,chunk_size,chunk_overlap,raw_content_name,base_name):
    nlp = spacy.load('en_core_web_md') #这个可以自己修改
    id_to_text = {}

    d = 300  # spacy决定的向量化之后的维度
    index = faiss.IndexFlatL2(d)  # 创建一个L2距离索引
    from langchain.text_splitter import CharacterTextSplitter
    text_splitter = CharacterTextSplitter(        
        separator = seperator,#测试是 ""
        chunk_size = chunk_size,#测试是500
        chunk_overlap  = chunk_overlap,#测试是10
        length_function = len,
    )
    with open(f"ExtBackend\\Messages\\LLM\\knowledge_base\\raw_content\\{raw_content_name}", "r") as f:
        Text = f.read() 
        texts = text_splitter.create_documents([Text])

        for i, text in enumerate(texts):
            doc = nlp(text.json())
            index.add(np.array([doc.vector]))  # 将文本向量添加到索引
            id_to_text[i] = json.loads(text.json())['page_content']  # 将文本和ID关联起来
        # 保存索引
        faiss.write_index(index, f"ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\{base_name}.index")

        # 保存映射
        with open(f"ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\{base_name}.pkl", 'wb') as f:
            pickle.dump(id_to_text, f)



'''对原文本使用spacy本地中文模型进行embedding'''
def vectorize_spacy_zh(seperator,chunk_size,chunk_overlap,raw_content_name,base_name):
    nlp = spacy.load('zh_core_web_md')
    id_to_text = {}

    d = 300  # spacy决定的向量化之后的维度
    index = faiss.IndexFlatL2(d)  # 创建一个L2距离索引
    from langchain.text_splitter import CharacterTextSplitter
    text_splitter = CharacterTextSplitter(        
        separator = seperator,#测试是 ""
        chunk_size = chunk_size,#测试是500
        chunk_overlap  = chunk_overlap,#测试是10
        length_function = len,
    )
    with open(f"ExtBackend\\Messages\\LLM\\knowledge_base\\raw_content\\{raw_content_name}", "r") as f:
        Text = f.read() 
        texts = text_splitter.create_documents([Text])

        for i, text in enumerate(texts):
            doc = nlp(text.json())
            index.add(np.array([doc.vector]))  # 将文本向量添加到索引
            id_to_text[i] = json.loads(text.json())['page_content']  # 将文本和ID关联起来
        # 保存索引
        faiss.write_index(index, f"ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\{base_name}.index")

        # 保存映射
        with open(f"ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\{base_name}.pkl", 'wb') as f:
            pickle.dump(id_to_text, f)