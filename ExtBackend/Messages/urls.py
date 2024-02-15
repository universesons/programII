from django.urls import path
from . import views

app_name = "messages"
urlpatterns = [
    path("getText/<int:question_id>", views.getNakedQuestion, name="result"),
    # path("postText/<str:content>/<int:qtype>", views.postNakedQuestion, name="receive"),
    path("postText/<str:url>/<str:content>/<int:qtype>", views.postNakedQuestion, name="receive"),
    path("recordQuestion/<str:url>/<int:crrPos>/<int:qid>/<int:qtype>/<str:stem>/<str:answer>/<str:analysis>", 
         views.recordQuestion, name="recordQuestion"),
    path("getQuestion/<str:url>/<int:crrPos>", views.getQuestion, name="getQuestion"),
    path("getQuestionList/<str:url>", views.getQuestionList, name="getQuestionList"),
    path("chatContent/<str:userContent>", views.postChatContent, name="postChatContent"),
]
