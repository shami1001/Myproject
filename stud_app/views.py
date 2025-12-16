from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Student

def home(request):
    return render(request, 'home.html')

@login_required
def about(request):
    return render(request, 'about.html')

@login_required
def register_student(request):
    if request.method == 'POST':
        Student.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            dob=request.POST.get('dob'),
            address=request.POST.get('address')
        )
        return render(request, 'student_form.html', {'success': True})

    return render(request, 'student_form.html')
