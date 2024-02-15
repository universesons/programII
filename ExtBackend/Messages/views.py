import json
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.utils import timezone
# from .LLM.SparkApi import input_text
from django.views.decorators.csrf import csrf_exempt
from .models import Question, Page

from .LLM.embeddings.query_chatglm import query_using_chatglm
from .LLM.embeddings.vectorize_chatglm import vectorize_chatglm

from .LLM.document_loaders.pdfLoader import RapidOCRPDFLoader

from langchain.chains import SimpleSequentialChain
from langchain.llms import chatglm
from langchain.prompts import PromptTemplate
from .LLM.LLM_ChatGLM import *

from .reptail.scripts.bilibili_subtitle import get_subtitles_in_range,get_all_subtitles,extract_bv
from .reptail.scripts.download_page_text import crawl_webpage,del_symbols
# from .LLM.configsimport 
import hashlib

import os

'''动态构建知识库的难题
首先需要一个数据库查询该页面是否已经被构建过
对于网页来说，url是非常管用的
但是对于本地文件，考虑使用hash作为唯一标识符.
并且每次都需要从前端发送 api_key，而不是保存到后端.
其次，对于浏览器阅读页面和视频浏览页面的处理逻辑，
构建知识库是一致的，
查询语句也差不多，但是可以写成两个函数'''
@csrf_exempt
def post_contents_page_glm(request,api_key,query_sentence,url,qtype):
    '''这个函数就专为浏览器阅读使用'''
    try:
        #先查询
        url_msg = Page().objects.get(url=url)
    except Page.DoesNotExist:
        # 没找到那就先构建向量数据库
        crawl_webpage(url=url)
        file_name = del_symbols(url=url)
        vectorize_chatglm(api_key=api_key,seperator='',chunk_size=200,chunk_overlap=10,raw_content_name=file_name,base_name=file_name)
    except Page.MultipleObjectsReturned:
        # 如果找到多个符合条件的实例，会抛出MultipleObjectsReturned异常
        print("Error!MultipleObjectsReturned")
        return

    matchedList = query_using_chatglm(api_key=api_key,base_name=url,query_sentence=query_sentence,query_k=2,threshold=1) #base_name怎么确定？
    if qtype == 0:
        modelResponse = GenerateChoiceQuestion(matchedList[0]) #用0吗？0应该是最匹配的片段
    elif qtype ==1:
        modelResponse = GenerateGapFillingQuestion(matchedList[0])
    elif qtype == 2:
        modelResponse = GenerateAnswerQuestion(matchedList[0])
        print(modelResponse)
    elif qtype == 3:
        modelResponse = GenerateProgrammingQuestion(matchedList[0])
    
    result = format_to_dict(modelResponse=modelResponse)
    print(f"result:{result}")

    receive_msg = Question(qstem=result['stem'], qtype=qtype,url=url_msg, answer=result['answer'], 
                        analysis=result['analysis'])
    receive_msg.save()

        
    return HttpResponse(json.dumps({"id": receive_msg.id}))

@csrf_exempt
def post_contents_video_glm(request,api_key,start_time,end_time,url,qtype):
    '''这个函数专为bilibilli视频浏览使用'''
    try:
        #先查询
        url_msg = Page().objects.get(url=url)
    except Page.DoesNotExist:
        # 没找到那就先构建向量数据库
        bv_number = extract_bv(url)
        subtitles = get_all_subtitles(f'ExtBackend\\Messages\\reptail\\bilibili_subtitle_files\\{bv_number}.json')
        file_name = del_symbols(url=url)
        with open(file_name,"w",encoding='utf-8') as f:
            f.write(subtitles)
        vectorize_chatglm(api_key=api_key,seperator='',chunk_size=200,chunk_overlap=10,raw_content_name=file_name,base_name=file_name)
    except Page.MultipleObjectsReturned:
        # 如果找到多个符合条件的实例，会抛出MultipleObjectsReturned异常
        print("Error!MultipleObjectsReturned")
        return

    query_sentence = get_subtitles_in_range(start_time,end_time)

    matchedList = query_using_chatglm(api_key=api_key,base_name=url,query_sentence=query_sentence,query_k=2,threshold=1) #base_name怎么确定？
    if qtype == 0:
        modelResponse = GenerateChoiceQuestion(matchedList[0]) #用0吗？0应该是最匹配的片段
    elif qtype ==1:
        modelResponse = GenerateGapFillingQuestion(matchedList[0])
    elif qtype == 2:
        modelResponse = GenerateAnswerQuestion(matchedList[0])
        print(modelResponse)
    elif qtype == 3:
        modelResponse = GenerateProgrammingQuestion(matchedList[0])
    
    result = format_to_dict(modelResponse=modelResponse)
    print(f"result:{result}")

    receive_msg = Question(qstem=result['stem'], qtype=qtype,url=url_msg, answer=result['answer'], 
                        analysis=result['analysis'])
    receive_msg.save()

        
    return HttpResponse(json.dumps({"id": receive_msg.id}))

# @csrf_exempt
# def post_contents_file_glm(request,api_key,query_sentence,url,qtype):
#     '''这个函数为文件上传使用。关于不同文件解析器的调用，因为对工厂模式不熟，故而选择使用分支语句
#         或者先仅仅支持pdf，以后再追加其他'''
#     try:
#         url_msg = Page().objects.get(url=url)
#     except Page.DoesNotExist:
#         # 没找到那就先构建向量数据库
        
#         file_name = del_symbols(url=url)
#         vectorize_chatglm(api_key=api_key,seperator='',chunk_size=200,chunk_overlap=10,raw_content_name=file_name,base_name=file_name)
#     except Page.MultipleObjectsReturned:
#         # 如果找到多个符合条件的实例，会抛出MultipleObjectsReturned异常
#         print("Error!MultipleObjectsReturned")
#         return

#     matchedList = query_using_chatglm(api_key=api_key,base_name=url,query_sentence=query_sentence,query_k=2,threshold=1) #base_name怎么确定？
#     if qtype == 0:
#         modelResponse = GenerateChoiceQuestion(matchedList[0]) #用0吗？0应该是最匹配的片段
#     elif qtype ==1:
#         modelResponse = GenerateGapFillingQuestion(matchedList[0])
#     elif qtype == 2:
#         modelResponse = GenerateAnswerQuestion(matchedList[0])
#         print(modelResponse)
#     elif qtype == 3:
#         modelResponse = GenerateProgrammingQuestion(matchedList[0])
    
#     result = format_to_dict(modelResponse=modelResponse)
#     print(f"result:{result}")

#     receive_msg = Question(qstem=result['stem'], qtype=qtype,url=url_msg, answer=result['answer'], 
#                         analysis=result['analysis'])
#     receive_msg.save()

        
#     return HttpResponse(json.dumps({"id": receive_msg.id}))


@csrf_exempt
def getNakedQuestion(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return HttpResponse(json.dumps({
                            "stem": question.qstem,
                            "type": question.qtype,
                            "answer": question.answer,
                            "analysis": question.analysis
                        }))

@csrf_exempt
def recordQuestion(request, url, crrPos, qid, qtype, stem, answer, analysis):
    _, created = Question.objects.get_or_create(url=url, position=crrPos, qid=qid, 
                                                       qstem=stem, qtype=qtype, 
                                                       answer=answer, analysis=analysis)
    if not created:
        return HttpResponse(json.dumps({"create": False}))
    Page.objects.get_or_create(url=url)
    return HttpResponse()

@csrf_exempt
def getQuestion(request, url, crrPos):
    questions = Question.objects.filter(url=url, position=crrPos)
    if questions:
        return HttpResponse(json.dumps({
            "get": True,
            "qid": questions[0].qid,
            "qtype": questions[0].qtype,
            "stem": questions[0].qstem,
            "answer": questions[0].answer,
            "analysis": questions[0].analysis
        }))
    return HttpResponse(json.dumps({"get": False}))

@csrf_exempt
def getQuestionList(request, url):
    questions = Question.objects.filter(url=url)
    page = Page.objects.filter(url=url)
    if questions:
        return HttpResponse(json.dumps([{
            "qid": question.qid,
            "qtype": question.qtype,
            "stem": question.qstem,
            "answer": question.answer,
            "analysis": question.analysis,
            "pageid": page[0].id,
            "position": question.position
        } for question in questions]))
    return HttpResponse(json.dumps([]))

@csrf_exempt
def postChatContent(request, userContent):
    matchedList=query_using_chatglm(userContent=userContent)
    inputContent = ""
    for sentence in matchedList:
        if sentence == "null":
            inputContent = "null"
        else:
            inputContent += sentence 
    llm = chatglm(temperature = 0.7)
    ChoiceQuestionTemplate = PromptTemplate(
        input_variables=["inputContent","userContent"],
        template="请根据如下提供的内容回答问题，若内容为null则请生成答案。提供的内容为:{modelContent};需要回答的问题是:{userContent}"
    )
    # output = ChoiceQuestionTemplate.format(inputContent,userContent)

    return HttpResponse(json.dumps({"modelResponse":output}))

'''这个函数的作用是接收前端的起始与终止字幕时间，然后匹配对应区间的字幕，利用对应区间的字幕去匹配原字幕文件的向量数据库，最后返回生成的题目'''
@csrf_exempt
def postChatContent(request,startTime,endTime,qType):
    # 返回问题id

    matchedList = query_using_chatglm(content)
    if qType == 0:
        modelResponse = GenerateChoiceQuestion(matchedList[0]) #先以0试试
    elif qType ==1:
        modelResponse = GenerateGapFillingQuestion(matchedList[0])
    elif qType == 2:
        modelResponse = GenerateAnswerQuestion(matchedList[0])
        print(modelResponse)
    elif qType == 3:
        modelResponse = GenerateProgrammingQuestion(matchedList[0])
    
    result = format_to_dict(modelResponse=modelResponse)
    print(f"result:{result}")
    receive_msg = Question(qstem=result['stem'], qtype=qtype, answer=result['answer'], 
                        analysis=result['analysis'])
    receive_msg.save()
    return HttpResponse(json.dumps({"id": receive_msg.id}))

#计算文件的hash作为唯一标识符
def calculate_file_hash(file_path):
    with open(file_path, 'rb') as f:
        file_data = f.read()
        file_hash = hashlib.sha256(file_data).hexdigest()
    return file_hash
