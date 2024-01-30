from django.http import HttpResponse
from django.shortcuts import render

from .models import TextMessageReceive

def index(request):
    latest_question_list = TextMessageReceive.objects.order_by("-pub_date")
    context = {"latest_question_list": latest_question_list}
    return render(request, "Messages/index.html", context)

def result(request, question_id):
    return HttpResponse("这里会返回问题 %s 的结果。" % question_id)