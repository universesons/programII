# from zhipuai import ZhipuAI
# import json
# import numpy as np
# import os


# aaa = os.getenv("ZHIPU_KEY")
# try:
#     client = ZhipuAI(api_key=aaa) 
#     response = client.embeddings.create(
#         model="embedding-2", #填写需要调用的模型名称
#         input="你好",
#     )
# except:
#     print('error')
# print(json.loads(response.model_dump_json())['data'])
# print(type(json.loads(response.model_dump_json())['data']))
# print(type(json.loads(response.model_dump_json())['data'][0]))
# print(json.loads(response.model_dump_json())['data'][0])


# print(json.loads(response.model_dump_json())['data'][0]['embedding'])
# print(type(json.loads(response.model_dump_json())['data'][0]['embedding']))
# print(len(json.loads(response.model_dump_json())['data'][0]['embedding']))



# print(np.array(json.loads(response.model_dump_json())['data'][0]['embedding']))
# print(type(np.array(json.loads(response.model_dump_json())['data'][0]['embedding'])))


# print(response['data'])
# with open ('D:\\myFirstExtension\\EduExtension-HIT\\ExtBackend\\Messages\\LLM\\embeddings\\tmp.txt',"w") as f:
#     for i in json.loads(response.model_dump_json())['data']:
    
# print(response)
# print(type(response))
# print(response.model_dump_json())
# print(type(response.model_dump_json()))

aaa = "ssss"
b = '{"page_content"' +aaa + ""