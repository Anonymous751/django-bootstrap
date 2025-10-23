# apps.core/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import UserRegisterationForm, UserLoginForm
from django.contrib.auth.models import User
<<<<<<< HEAD
=======
from django.contrib.auth.decorators import login_required
>>>>>>> 6a671d0 (All Product and Cart Features Done...)

def register_view(request):
    if request.method == 'POST':
        form = UserRegisterationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please login.")
            return redirect('login')
    else:
        form = UserRegisterationForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
<<<<<<< HEAD
            email = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            try:
                user_obj = User.objects.get(email=email)
                user = authenticate(username=user_obj.username, password=password)
                if user:
                    login(request, user)
                    messages.success(request, f"Welcome, {user.username}!")
                    return redirect('homepage')
            except User.DoesNotExist:
                messages.error(request, "Invalid credentials")
    else:
        form = UserLoginForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.info(request, "Logged out successfully")
    return redirect('homepage')
=======
            email = form.cleaned_data.get('username')  # field from form
            password = form.cleaned_data.get('password')
            
            # Authenticate using email backend
            user = authenticate(request, username=email, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f"Welcome, {user.username}!")
                return redirect('dashboard')
            else:
                messages.error(request, "Invalid email or password.")
    else:
        form = UserLoginForm()
        
    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, "Logged out successfully")
    return redirect('home')

@login_required
def dashboard_view(request):
    return render(request, "accounts/dashboard.html")

>>>>>>> 6a671d0 (All Product and Cart Features Done...)
