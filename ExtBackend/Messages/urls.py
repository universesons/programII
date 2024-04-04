from django.urls import path
from . import views

app_name = "messages"
urlpatterns = [
    path("getText/<int:question_id>", views.getNakedQuestion, name="result"),
    path("getText_pre/<int:question_id>", views.getNakedQuestion_pre, name="result"),
    path("postText", views.post_contents_page_glm, name="receive_content"),
    path("postVideo",views.post_contents_video_glm,name="receive_video_subtitle"),
    path("postImg",views.post_img,name="receive_video_subtitle"),
    path("postUrl", views.record_Url_qNum, name="record_Url_qNum"),
    path("detectPage",views.is_Marked_url,name="isMarked_page"),    
    path("pregenerateProblems",views.preGenerate_text,name="Pregenerate"),    
    path("recordQuestion",views.recordQuestion_text,name="record_text"),    
    path("qTest",views.q_Test,name="q_Test"),    #测试函数一
    path("qpreInstallTest",views.q_pre_Test,name="q_pre_Test"),    #测试函数二
    path("chatWithModel",views.chat_with_model_glm4,name="chat"),   
    path("getPreinstall",views.get_Preinstall_Question,name="getPreinstall"),
    path("getHistoryInPage",views.getHistoryInPage,name="getHistoryInPage"),
    path("getPyCode",views.Interpret_pyCode,name="parsePyCode"),
    path("postInputsGLM",views.getUserInput_GLM,name="postInputs"),
    path("rating",views.user_rating,name="rating"),

]
