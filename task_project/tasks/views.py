from django.shortcuts import render , redirect
from django.http import JsonResponse
from .models import Task 
import json

def index(request):
    tasks = Task.objects.all().order_by('-created_at') #Newest First
    return render(request,'tasks/index.html',{'tasks':tasks})

def add_task(request):
   if request.method == 'POST':
      title = request.POST.get('title')
      if title:
         Task.objects.create(title=title)
         return redirect('index')

def update_task(request, task_id):
    if request.method == 'POST':
      task = Task.objects.get(id=task_id)
      data = json.loads(request.body)
      task.completed = data.get('completed',False)
      task.save()
      return JsonResponse({'status': 'success'})
    
def delete_task(request, task_id):
   if request.method == 'POST':
      task = Task.objects.get(id=task_id)
      task.delete()
      return redirect('index')

