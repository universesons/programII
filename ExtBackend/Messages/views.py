from django.shortcuts import render
from rest_framework import viewsets

# Create your views here.
from Messages.models import Answers
from Messages.serializer import MessagesSerializer


class MessagesViewSet(viewsets.ModelViewSet):
    queryset = Answers.objects.all()
    serializer_class = MessagesSerializer
