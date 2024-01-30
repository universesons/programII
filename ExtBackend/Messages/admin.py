from django.contrib import admin

from .models import TextMessageReceive, TextMessageReturn

admin.site.register(TextMessageReceive)
admin.site.register(TextMessageReturn)