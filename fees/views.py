from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Fee
from .forms import FeeForm
from students.models import Student


def is_admin(user):
    return user.is_authenticated and user.role == 'admin'


def is_student(user):
    return user.is_authenticated and user.role == 'student'


@user_passes_test(is_admin, login_url='login')
def add_fee(request):
    if request.method == 'POST':
        form = FeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Fee record added successfully!')
            return redirect('add_fee')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = FeeForm()

    return render(request, 'fees/add_fee.html', {'form': form})


@user_passes_test(is_student, login_url='login')
def view_fees(request):
    student = Student.objects.get(user=request.user)
    fees = Fee.objects.filter(student=student).order_by('-due_date')

    return render(request, 'fees/view_fees.html', {'fees': fees})