from django.db import models

class Question(models.Model):
    url = models.CharField(max_length=200, default="")
    qid = models.IntegerField(default=0)
    qstem = models.CharField(max_length=2000, default="")
    qtype = models.IntegerField(default=1)
    readMode = models.IntegerField(default=1)# 1是文字，0是视频
    position = models.IntegerField(default=0)
    answer = models.CharField(max_length=2000, default="")
    analysis = models.CharField(max_length=2000, default="")
    rate = models.IntegerField(default=5)
    def __str__(self):
        return "Answer:" + self.answer + "\nAnalysis:" + self.analysis
    
class Page(models.Model):
    url = models.CharField(max_length=200)
    qNum = models.IntegerField(default = 0)
    pageId = models.IntegerField(default = 0)

class PreInstallQuestion(models.Model):
    url = models.CharField(max_length=200, default="")
    qid = models.FloatField(default=0)
    qstem = models.CharField(max_length=2000, default="")
    qtype = models.IntegerField(default=1)
    readMode = models.IntegerField(default=1)# 1是文字，0是视频
    position = models.IntegerField(default=0)
    answer = models.CharField(max_length=2000, default="")
    analysis = models.CharField(max_length=2000, default="")

    def __str__(self):
        return "Answer:" + self.answer + "\nAnalysis:" + self.analysis

