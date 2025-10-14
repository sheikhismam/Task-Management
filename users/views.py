from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.shortcuts import redirect
from users.forms import *
from django.contrib.auth import authenticate, login, logout
# Create your views here.
def sign_up(request):
    form = CustomRegisterForm()
    if request.method == "POST":
        form = CustomRegisterForm(request.POST)
        if form.is_valid():
            redirect('user-created')
            form.save()
        else:
            print("Form is not valid")
    return render(request, 'registration/register.html', {'form': form})

def user_created(request):
    return HttpResponse("<h1>User Created Successfully</h1>")

def sign_in(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        print('Doc:', username, password)
        user = authenticate(request, username=username, password=password)
        print(user)
        if user is not None:
            login(request, user)
            return redirect('home')
            
    return render(request, 'registration/login.html')

def sign_out(request):
    if request.method == "POST":
        logout(request)
        return redirect('sign-in')