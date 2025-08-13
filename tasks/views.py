from django.shortcuts import render
from django.http import HttpResponse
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
    return render(request, 'task_form.html')