from django.contrib import admin

from .models import Question, Page,PreInstallQuestion

admin.site.register(Question)
admin.site.register(Page)
admin.site.register(PreInstallQuestion)