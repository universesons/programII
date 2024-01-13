from django.db import models

class Message(models.Model):
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created',]

class TextMessage(Message):
    content = models.CharField(max_length=500, blank=False, default='')
