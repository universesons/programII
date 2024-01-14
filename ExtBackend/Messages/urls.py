from django.urls import path, include
from Messages import views
from rest_framework.urlpatterns import format_suffix_patterns

urlpatterns = [
    path('TextMessage/', views.TextMessageViewSet.as_view({'get': 'list',
                                                           'post': 'create'})),
]

urlpatterns = format_suffix_patterns(urlpatterns)