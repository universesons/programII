from django.shortcuts import render
from rest_framework import generics, viewsets
from Messages.models import TextMessage
from Messages.serializer import TextMessagesSerializer

class TextMessageList(generics.ListCreateAPIView):
    queryset = TextMessage.objects.all()
    serializer_class = TextMessagesSerializer

class TextMessageDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = TextMessage.objects.all()
    serializer_class = TextMessagesSerializer