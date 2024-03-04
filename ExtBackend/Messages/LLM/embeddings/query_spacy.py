import spacy
import numpy as np
import faiss
import pickle
import json
# nlp = spacy.load('en_core_web_md')

# index = faiss.read_index('ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\vector2.index')

# with open('ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\id_to_text2.pkl', 'rb') as f:
#     id_to_text = pickle.load(f)

# query = "pip install langchain-openai"
# query_vector = np.array([nlp(query).vector])


# D, I = index.search(query_vector, k=2)

# for i in I[0]:
#     print("-"*100)
#     print(id_to_text[i])

'''使用spacy本地英文模型执行query操作'''
def query_using_spacy_en(base_name,query_sentence,query_k,threshold):

    query_res = []
    # threshold = threshold

    nlp = spacy.load('en_core_web_md')

    index = faiss.read_index(f'ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\{base_name}.index')

    with open(f'ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\{base_name}.pkl', 'rb') as f:
        id_to_text = pickle.load(f)

    query_vector = np.array([nlp(query_sentence).vector])

    D, I = index.search(query_vector, k=query_k)#测试的时候query_k是2

    if D[0][0] > threshold:
        query_res.append["null"]
    else:
        for i in I[0]:
            # print("-"*100)
            query_res.append(id_to_text[i])
    
    return query_res


'''使用spacy本地中文模型执行query操作'''
def query_using_spacy_en(base_name,query_sentence,query_k,threshold):

    query_res = []
    # threshold = threshold

    nlp = spacy.load('zh_core_web_md')

    index = faiss.read_index(f'ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\{base_name}.index')

    with open(f'ExtBackend\\Messages\\LLM\\knowledge_base\\vector_store\\{base_name}.pkl', 'rb') as f:
        id_to_text = pickle.load(f)

    query_vector = np.array([nlp(query_sentence).vector])

    D, I = index.search(query_vector, k=query_k)#测试的时候query_k是2

    if D[0][0] > threshold:
        query_res.append["null"]
    else:
        for i in I[0]:
            # print("-"*100)
            query_res.append(id_to_text[i])
    
    return query_res

# def ccc():
nlp = spacy.load('zh_core_web_md')
print(nlp)
print("+"*100)

