from django.http import HttpResponse
from django.shortcuts import render,redirect
from users.forms import RegisterForm
# Create your views here.

from django.shortcuts import render
from django.http import HttpResponse
from .forms import RegisterForm

def register(request):
    success_message = ""
    
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            success_message = "Registration successful!"
            form = RegisterForm()  # ✅ clear the form after submit
    else:
        form = RegisterForm()  # blank form initially

    return render(request, 'register.html', {'form': form, 'success_message': success_message})

