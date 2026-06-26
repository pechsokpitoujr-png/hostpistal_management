from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
# Create your views here.

def userlogin(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(
            request, 
            username=username, 
            password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, "login Successful!")
            return redirect("home")

        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'Report/login.html')

def userLogout(request):
    logout(request)
    messages.info(request, "You have been logged out successfully.")
    return redirect("login")

@login_required
def report(request):
    return render(request,'Report/home.html')
