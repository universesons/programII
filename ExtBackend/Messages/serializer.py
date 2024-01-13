from rest_framework import serializers

from Messages.models import Message, TextMessage

class TextMessagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = TextMessage
        fields = ['id', 'content']