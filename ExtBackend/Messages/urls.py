from django.urls import path, include
from Messages import views
from rest_framework.urlpatterns import format_suffix_patterns

urlpatterns = [
    path('TextMessage/', views.TextMessageList.as_view()),
    path('TextMessage/<int:pk>/', views.TextMessageDetail.as_view()),
]

urlpatterns = format_suffix_patterns(urlpatterns)