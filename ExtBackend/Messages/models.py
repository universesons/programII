from django.db import models

# Create your models here.
class Answers(models.Model):
    index = models.IntegerField(blank=True, null=True)
    content = models.CharField(max_length=300, blank=True, null=True)