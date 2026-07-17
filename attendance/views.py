from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Attendance
from .forms import AttendanceForm
from teachers.models import Teacher
from students.models import Student


def is_teacher(user):
    return user.is_authenticated and user.role == 'teacher'


def is_student(user):
    return user.is_authenticated and user.role == 'student'


@user_passes_test(is_teacher, login_url='login')
def mark_attendance(request):
    teacher = Teacher.objects.get(user=request.user)

    if request.method == 'POST':
        form = AttendanceForm(request.POST, teacher=teacher)
        if form.is_valid():
            attendance = form.save(commit=False)
            attendance.marked_by = teacher
            try:
                attendance.save()
                messages.success(request, 'Attendance marked successfully!')
            except Exception:
                messages.error(request, 'Attendance for this student/subject/date already exists.')
            return redirect('mark_attendance')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = AttendanceForm(teacher=teacher)

    return render(request, 'attendance/mark_attendance.html', {'form': form})

@user_passes_test(is_student, login_url='login')
def view_attendance(request):
    student = Student.objects.get(user=request.user)
    records = Attendance.objects.filter(student=student).order_by('-date')

    total = records.count()
    present = records.filter(status='present').count()
    percentage = round((present / total) * 100, 2) if total > 0 else 0

    return render(request, 'attendance/view_attendance.html', {
        'records': records,
        'percentage': percentage,
        'total': total,
        'present': present,
    })