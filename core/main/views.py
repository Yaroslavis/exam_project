from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from datetime import datetime

from .models import Application
from .forms import RegisterForm

def home(request):
    return render(request, 'home.html')

def logout_view(request):
    logout(request)
    return redirect('home')

def register_view(request):
    form = RegisterForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password'])
        user.save()
        login(request, user)
        return redirect('home')
    return render(request, 'register.html', {'form': form})

@login_required
def create_application(request):
    if request.method == 'POST':
        raw_date = request.POST.get('start_date')
        try:
            parsed_date = datetime.strptime(raw_date, '%d.%m.%Y').date()
        except ValueError:
            return render(request, 'create.html', {'error': 'Дата должна быть в формате ДД.ММ.ГГГГ'})
        Application.objects.create(
            user=request.user,
            course_name=request.POST.get('course_name'),
            start_date=parsed_date,
            payment_method=request.POST.get('payment_method'),
        )
        return redirect('my')
    return render(request, 'create.html')

@login_required
def my_applications(request):
    apps = Application.objects.filter(user=request.user)
    return render(request, 'my.html', {'apps': apps})
