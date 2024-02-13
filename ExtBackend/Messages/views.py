import json
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.utils import timezone
from .LLM.SparkApi import input_text
from django.views.decorators.csrf import csrf_exempt

from .models import Question, Page

@csrf_exempt
def postNakedQuestion(request, content,qtype):
    receive_msg = Question(qstem=content, qtype=qtype, answer=content, 
                           analysis=content)
    receive_msg.save()
    # 返回问题id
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