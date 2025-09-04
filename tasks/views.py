from django.shortcuts import render
from django.http import HttpResponse
from tasks.forms import TaskForm, TaskModelForm
from tasks.models import Employee, Task, TaskDetail, Project
from datetime import date
from django.db.models import Q, Count, Max, Min, Avg, Sum
# Create your views here.
def home(request):
    return HttpResponse('Something')

def user_dashboard(request):
    return render(request, 'dashboard/user_dashboard.html')

def manager_dashboard(request):
    return render(request, 'dashboard/manager_dashboard.html')

def test(request):
    return render (request, 'test.html')

def create_task(request):
    employees = Employee.objects.all()
    form = TaskModelForm()        # for get method
    if request.method == "POST":                # for post method
        form = TaskModelForm(request.POST)
        if form.is_valid():
            '''For django Model form data'''
            form.save()
            return render(request, 'task_form.html', {'form': form}, message="Task added successfully!")

    context = {
        'form': form
    }
    return render(request, 'task_form.html', context)

def view_task(request):

    # projects = Project.objects.prefetch_related('task_set').aggregate(num_of_task=Count('id'))
    projects = Project.objects.annotate(num_of_tasks=Count('task')).order_by('num_of_tasks')
    return render(request, 'show_task.html', {'projects': projects})


         