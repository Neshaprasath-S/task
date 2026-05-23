from django.contrib import admin

# Register your models here.from django import admin
from .models import student, subject, Mark

admin.site.register(student)
admin.site.register(subject)    
admin.site.register(Mark)
