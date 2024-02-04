from django.shortcuts import get_object_or_404, render
from django.http import HttpResponse, HttpResponseRedirect
from django.utils import timezone
from .LLM.SparkApi import input_text
from django.views.decorators.csrf import csrf_exempt

from .models import TextMessageReceive, TextMessageReturn

@csrf_exempt
def index(request):
    latest_question_list = TextMessageReceive.objects.order_by("-pub_date")
    context = {"latest_question_list": latest_question_list}
    return render(request, "Messages/index.html", context)

@csrf_exempt
def result(request, question_id):
    if question_id <= 0: # 默认返回最新的
        question = TextMessageReceive.objects.order_by("-pub_date")[0]
    else: # 返回指定问题答案
        question = get_object_or_404(TextMessageReceive, pk=question_id)

    content = input_text(question.content)
    return_msg = TextMessageReturn(content=content, question=question)
    return_msg.save()

    return HttpResponse(question.content)

@csrf_exempt
def receive(request, content):
    receive_msg = TextMessageReceive(content=content, pub_date=timezone.now())
    receive_msg.save()
    # 返回问题id
    return HttpResponse(receive_msg.id)
