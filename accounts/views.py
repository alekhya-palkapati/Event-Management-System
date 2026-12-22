from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages
from .models import UserProfile
from django.contrib.auth import authenticate, login,logout
from django.views.decorators.http import require_POST




# Create your views here.

def register(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        role = request.POST.get('role')

        if not all([name, username, email, phone,
                    password, confirm_password, role]):
            messages.error(request, "All fields are required")

        elif password != confirm_password:
            messages.error(request, "Passwords do not match")

        elif role not in ['Organizer', 'Customer']:
            messages.error(request, "Invalid role")

        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")

        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")

        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=name
            )

            UserProfile.objects.create(
                user=user,
                phone=phone,
                role=role
            )

            messages.success(request, "Registration successful")
            return redirect('login')

    return render(request, 'accounts/register.html')

def user_login(request):
 

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('home')

        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'accounts/login.html')

def home(request):
    return render(request,'home.html')
@require_POST
def user_logout(request):
    logout(request)
    return redirect('login')
