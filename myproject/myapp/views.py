from django.shortcuts import render
import os 
from dotenv import load_dotenv
# Create your views here.
def base(request):
    return render(request, 'myapp/base.html')

def home(request):
    return render(request, 'myapp/home.html')

def login(request):
    return render(request, 'myapp/login.html')

def signup(request):
    return render(request, 'myapp/signup.html')

def message(request):
    return render(request,'myapp/message.html')