from rest_framework import serializers

from Messages.models import Answers


class MessagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Answers
        fields = '__all__'