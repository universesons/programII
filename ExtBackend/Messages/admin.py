from django.contrib import admin

from .models import Question, Page

admin.site.register(Question)
admin.site.register(Page)