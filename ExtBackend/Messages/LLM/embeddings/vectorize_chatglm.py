import numpy as np
import faiss
import pickle
from langchain import text_splitter
from zhipuai import ZhipuAI
import json
import os
from langchain.text_splitter import CharacterTextSplitter
import time
import traceback

# zhipu_key = os.getenv("ZHIPU_KEY")
# id_to_text = {}

# d = 1024 # 智谱AI

# index = faiss.IndexFlatL2(d)  # 创建一个L2距离索引

# text_splitter = CharacterTextSplitter(        
#     separator = "",
#     chunk_size = 500,
#     chunk_overlap  = 10,
#     length_function = len,
# )
# client = ZhipuAI(api_key=zhipu_key)
# with open("ExtBackend\\Messages\\LLM\\knowledge_base\\raw_content\\function.txt", "r",encoding='utf-8') as f:
#     Text = f.read() 
#     texts = text_splitter.create_documents([Text])
#     for i, chunk in enumerate(texts):
#         # print(type(json.loads(chunk.json())["page_content"]))
#         # print(json.loads(chunk.json())["page_content"])
#         tmp_str = json.loads(chunk.json())["page_content"]
#         id_to_text[i] = tmp_str
#         try: 
#             response = client.embeddings.create(
#                 model="embedding-2", 
#                 input=tmp_str,
#             )
#             # print(response)
#             embedding = np.array(json.loads(response.model_dump_json())['data'][0]['embedding']).reshape(1, -1)
#             index.add(embedding)  # 将一维数组转换为二维数组
#             print("-"*110)
#             print(f"第{i}次成功")
#             # time.sleep(0.2)
#         except:
#             print(f'error {traceback.format_exc()}')
#             exit()

#     # 保存索引
#     faiss.write_index(index, "ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\function.index")

#     # 保存映射
#     with open("ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\function.pkl", 'wb') as f:
#         pickle.dump(id_to_text, f)

#     print("*"*100)
#     print("success!")
'''对原文本使用chatgml提供的向量模型进行embedding'''
def vectorize_chatglm(api_key,seperator,chunk_size,chunk_overlap,raw_content_name,base_name):
    id_to_text = {}

    d = 1024 # 智谱AI embedding维度
    # 设置绝对路径
    raw_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),  f"knowledge_base\\raw_content\\{raw_content_name}")
    pkl_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),  f"knowledge_base\\vector_store\\{base_name}.pkl")
    index_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),  f"knowledge_base\\vector_store\\{base_name}.index")
    
    index = faiss.IndexFlatL2(d)  # 创建一个L2距离索引

    text_splitter = CharacterTextSplitter(        
        separator = seperator,#测试时候是 ""
        chunk_size = chunk_size, #测试时候是500
        chunk_overlap  = chunk_overlap, #测试时候是10
        length_function = len,
    )
    client = ZhipuAI(api_key=api_key)
    with open(raw_path, "r",encoding='utf-8') as f:
        Text = f.read() 
        texts = text_splitter.create_documents([Text])
        for i, chunk in enumerate(texts):
            tmp_str = json.loads(chunk.json())["page_content"]
            id_to_text[i] = tmp_str
            try: 
                response = client.embeddings.create(
                    model="embedding-2", 
                    input=tmp_str,
                )
                embedding = np.array(json.loads(response.model_dump_json())['data'][0]['embedding']).reshape(1, -1)
                index.add(embedding)  # 将一维数组转换为二维数组
                print("-"*110)
                print(f"第{i}次embedding成功")
            except:
                print(f'error {traceback.format_exc()}')
                exit()

        # 保存索引
        faiss.write_index(index, index_path)
        print("索引文件构建成功")
        # 保存映射
        with open(pkl_path, 'wb') as f:
            pickle.dump(id_to_text, f)
        print("映射文件构建成功")

# if __name__ == "__main__":
    # print(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),  f"knowledge_base\\vectory_store\\sss.index"))
    # vectorize_chatglm(os.getenv('ZHIPU_KEY'),'',200,10,'readme','readme')