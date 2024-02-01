from django.db import models

class TextMessageReceive(models.Model):
    content = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published")

    def __str__(self):
        return "Me:" + self.content

class TextMessageReturn(models.Model):
    question = models.ForeignKey(TextMessageReceive, on_delete=models.CASCADE)
    content = models.CharField(max_length=200)

    def __str__(self):
        return "Spark:" + self.content
