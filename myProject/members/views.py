from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm #imports the default form to create a user 
from .forms import CreateUserForm #imports the form created from forms.py
from .models import *

#Views are created here.
def index(request): 
    return render(request, 'index.html')

def home(request): 
    return render(request, 'home.html')

def signup(request):
    form = CreateUserForm()

    if request.method == 'post':
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')

    context = {'form': form}
    return render(request, 'signup.html', context)

def loginPage(request):
    return render(request, 'login.html')

def about(request):
    return render(request, 'about.html')

def contact(request): 
    return render(request, 'contact.html')

def logout(request): 
    return render(request, 'index.html')