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

# 新增：有害内容检测记录模型
class HarmfulContentDetection(models.Model):
    """有害内容检测记录"""
    url = models.CharField(max_length=500, default="")
    selected_text = models.TextField()  # 被检测的文本
    detection_time = models.DateTimeField(auto_now_add=True)  # 检测时间
    is_harmful = models.BooleanField(default=False)  # 是否有害
    harm_types = models.JSONField(default=list)  # 有害类型列表
    confidence = models.FloatField(default=0.0)  # 置信度
    reasons = models.JSONField(default=list)  # 检测原因
    suggestions = models.JSONField(default=list)  # 改进建议
    user_feedback = models.CharField(max_length=50, default="", blank=True)  # 用户反馈：agree/disagree/neutral
    
    class Meta:
        ordering = ['-detection_time']
    
    def __str__(self):
        return f"检测记录 - {self.detection_time.strftime('%Y-%m-%d %H:%M')} - {'有害' if self.is_harmful else '安全'}"

# 新增：用户反馈模型
class UserFeedback(models.Model):
    """用户对检测结果的反馈"""
    detection = models.ForeignKey(HarmfulContentDetection, on_delete=models.CASCADE, related_name='feedbacks')
    feedback_type = models.CharField(max_length=20, choices=[
        ('agree', '同意检测结果'),
        ('disagree', '不同意检测结果'),
        ('partial', '部分同意'),
    ])
    comment = models.TextField(blank=True, default="")  # 用户评论
    created_time = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"用户反馈 - {self.feedback_type}"