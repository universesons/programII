from django.urls import path, include
from rest_framework.routers import DefaultRouter

from Messages import views


router = DefaultRouter()
router.register('messages', views.MessagesViewSet)

urlpatterns = [
    path('', include(router.urls)),
]