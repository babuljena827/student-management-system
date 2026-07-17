from django.db.models import Q
import json
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import StudentCreationForm
from .models import Student
from attendance.models import Attendance
from grades.models import Grade


def is_admin(user):
    return user.is_authenticated and user.role == 'admin'


@login_required
def student_dashboard(request):
    context = {}

    if request.user.role == 'student':
        try:
            student = Student.objects.get(user=request.user)
            records = Attendance.objects.filter(student=student)
            total = records.count()
            present = records.filter(status='present').count()
            attendance_percentage = round((present / total) * 100, 2) if total > 0 else 0

            grades = Grade.objects.filter(student=student).order_by('date')
            grade_labels = [g.subject.code for g in grades]
            grade_values = [g.percentage for g in grades]

            context = {
                'attendance_percentage': attendance_percentage,
                'grade_labels': json.dumps(grade_labels),
                'grade_values': json.dumps(grade_values),
            }
        except Student.DoesNotExist:
            pass

    return render(request, 'students/dashboard.html', context)


@user_passes_test(is_admin, login_url='login')
def add_student(request):
    if request.method == 'POST':
        form = StudentCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
            return redirect('add_student')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = StudentCreationForm()

    return render(request, 'students/add_student.html', {'form': form})


@user_passes_test(is_admin, login_url='login')
def search_students(request):
    query = request.GET.get('q', '')
    students = Student.objects.select_related('user', 'course').all()

    if query:
        students = students.filter(
            Q(user__first_name__icontains=query) |
            Q(user__last_name__icontains=query) |
            Q(roll_number__icontains=query)
        )

    return render(request, 'students/search_students.html', {
        'students': students,
        'query': query,
    })