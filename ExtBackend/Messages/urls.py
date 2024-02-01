from django.urls import path
from . import views

app_name = "messages"
urlpatterns = [
    path("", views.index, name="index"),
    path("<int:question_id>", views.result, name="result"),
    path("post/<str:content>", views.receive, name="receive"),
]
