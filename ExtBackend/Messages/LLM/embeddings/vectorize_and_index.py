import spacy
import numpy as np
import faiss
import pickle
from langchain import text_splitter

nlp = spacy.load('en_core_web_md')

id_to_text = {}

d = 300  # spacy决定的向量化之后的维度
index = faiss.IndexFlatL2(d)  # 创建一个L2距离索引
# texts = ["This is a sentence.", "This is another sentence."] 
from langchain.text_splitter import CharacterTextSplitter
text_splitter = CharacterTextSplitter(        
    separator = "",
    chunk_size = 500,
    chunk_overlap  = 10,
    length_function = len,
)
with open("test.mhtml", "r") as f:
    Text = f.read() 
    texts = text_splitter.create_documents([Text])
    # print(texts[0])
    # print(texts[1])


    for i, text in enumerate(texts):
        print(text.json())
        doc = nlp(text.json())
        index.add(np.array([doc.vector]))  # 将文本向量添加到索引
        id_to_text[i] = text.json()  # 将文本和ID关联起来

    # 保存索引
    faiss.write_index(index, 'vector2.index')

    # 保存映射
    with open('id_to_text2.pkl', 'wb') as f:
        pickle.dump(id_to_text, f)
