from django.urls import path
from . import views

app_name = "messages"
urlpatterns = [
    # path("getText/<int:question_id>", views.getNakedQuestion, name="result"),
    path("postText", views.post_contents_page_glm, name="receive_content"),
    path("postVideo",views.post_contents_video_glm,name="receive_video_subtitle"),
    path("postUrl", views.record_Url_qNum, name="record_Url_qNum"),
    path("detectPage",views.is_Marked_url,name="isMarked_page"),    
    path("pregenerateProblems",views.preGenerate_text,name="Pregenerate"),    
    path("recordQuestion",views.recordQuestion_text,name="record_text"),    
    path("qTest",views.q_Test,name="q_Test"),    #测试函数一
    path("qpreInstallTest",views.q_pre_Test,name="q_pre_Test"),    #测试函数二
    path("chatWithModel",views.chat_with_model_glm4,name="chat"),   
    path("getPreinstall",views.get_Preinstall_Question,name="getPreinstall"),       
    # path("postText/<str:content>/<int:qtype>", views.ttt, name="receive_content"),recordQuestion
    # path("postText/<str:content>/<int:qtype>", views.ttt, name="receive_content"),recordQuestion
# 
    # path("postText/<str:content>/<int:qtype>", views.ttt, name="receive_content"),recordQuestion
    # path("postVideo/<str:url>/<str:start_time>/<str:end_time>/<int:qtype>", views.post_contents_video_glm, name="receive_video"),
    # path("recordQuestion/<str:url>/<int:crrPos>/<int:qid>/<int:qtype>/<str:stem>/<str:answer>/<str:analysis>", 
    #      views.recordQuestion, name="recordQuestion"),
    # path("getQuestion/<str:url>/<int:crrPos>", views.getQuestion, name="getQuestion"),
    # path("getQuestionList/<str:url>", views.getQuestionList, name="getQuestionList"),
    # path("chatContent/<str:userContent>", views.postChatContent, name="postChatContent"),
]
