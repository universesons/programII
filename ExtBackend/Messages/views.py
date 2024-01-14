from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework import status
from Messages.models import TextMessage
from Messages.serializer import TextMessagesSerializer
from Messages.SparkApi import input_text

class TextMessageViewSet(viewsets.ModelViewSet):
    queryset = TextMessage.objects.all()
    serializer_class = TextMessagesSerializer

    def create(self, request):
        serializer = TextMessagesSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        if request.method == "POST":
            text = request.data["text"]
            answer = input_text(text)
            secdata = {
                "content": answer,
            }
            serializer = TextMessagesSerializer(data=secdata)
            serializer.is_valid(raise_exception=True)
            serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)