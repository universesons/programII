import json
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.utils import timezone
# from .LLM.SparkApi import input_text
from django.views.decorators.csrf import csrf_exempt
from .models import Question, Page
from .LLM.embeddings.query_chatglm import query_using_chatglm
from langchain.chains import SimpleSequentialChain
from langchain.llms import chatglm
from langchain.prompts import PromptTemplate
from .LLM.LLM_ChatGLM import *
import os

@csrf_exempt
def postNakedQuestion(request, content,qtype):
    # 返回问题id
    print(f"content:{content}")
    qtype = 2
    print(f"qtype:{qtype}")
    matchedList = query_using_chatglm(content)
    if qtype == 0:
        modelResponse = GenerateChoiceQuestion(matchedList[0]) #先以0试试
    elif qtype ==1:
        modelResponse = GenerateGapFillingQuestion(matchedList[0])
    elif qtype == 2:
        modelResponse = GenerateAnswerQuestion(matchedList[0])
        print(modelResponse)
    elif qtype == 3:
        modelResponse = GenerateProgrammingQuestion(matchedList[0])
    
    result = format_to_dict(modelResponse=modelResponse)
    print(f"result:{result}")
    receive_msg = Question(qstem=result['stem'], qtype=qtype, answer=result['answer'], 
                        analysis=result['analysis'])
    receive_msg.save()
    return HttpResponse(json.dumps({"id": receive_msg.id}))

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


