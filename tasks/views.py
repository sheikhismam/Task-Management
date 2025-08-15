from django.shortcuts import render
from django.http import HttpResponse
from tasks.forms import TaskForm, TaskModelForm
from tasks.models import Employee, Task
# Create your views here.
def home(request):
    return HttpResponse('Something')

def user_dashboard(request):
    return render(request, 'dashboard/user_dashboard.html')

def manager_dashboard(request):
    return render(request, 'dashboard/manager_dashboard.html')

def test(request):
    return render (request, 'dashboard/test')

def create_task(request):
    # employees = Employee.objects.all()
    form = TaskModelForm() # for GET
    if request.method == "POST":
        form = TaskModelForm(request.POST)
        if form.is_valid():
            '''For Django Model form data'''
            form.save()

            return render(request, 'task_form.html', {'form': form, 'message': 'task added successfully'})

            '''for Django Form data'''
            # data = form.cleaned_data
            # title =  data.get('title')
            # description = data.get('description')
            # due_date = data.get('due_date')
            # assigned_to = data.get('assigned_to') 

            # task = Task.objects.create(
            #     title=title, description=description, due_date=due_date)
            
            # # Assign employee to task
            # for emp_id in assigned_to:
            #     employee = Employee.objects.get(id=emp_id)
            #     task.assigned_to.add(employee)

            # return HttpResponse('Task Added successfully!')

    context = {
        'form': form
    }
    return render(request, 'task_form.html', context)


def view_task(request):
    # retrieve all data from task model
    tasks = Task.objects.all()

    # retrieve a specific task
    task_3 = Task.objects.get(id=1)

    # fetch the first task
    first_task = Task.objects.first()

    return render(request, 'show_task.html', {'tasks': tasks, 'task_3': task_3, 'first_task': first_task})