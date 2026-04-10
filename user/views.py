from django.shortcuts import render , redirect
from . forms import RegistrationForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

# Create your views here.
def register(request):
    form = RegistrationForm()
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    context = {
        'form': form
    }
    return render(request,'register.html',context)


def log_in(request):
    msg = ''
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        print(username,password)
        user = authenticate(request, username = username, password = password)
        if user is not None:
            print(user)
            login(request,user)
            return redirect('home')
        else:
            msg = 'Invalid Credentials'
    context = {
        'msg':msg
    }
    return render(request,'login.html',context)

def log_out(request):
    logout(request)
    return redirect('login')
