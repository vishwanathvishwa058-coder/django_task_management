from django.contrib import admin
from .models import Task

# This line tells Django: "Show the Task model on the Admin page"
@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'completed', 'created_at')