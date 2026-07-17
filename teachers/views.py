from django.db.models import Q
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import TeacherCreationForm
from .models import Teacher


def is_admin(user):
    return user.is_authenticated and user.role == 'admin'


@login_required
def teacher_dashboard(request):
    return render(request, 'teachers/dashboard.html')


@user_passes_test(is_admin, login_url='login')
def add_teacher(request):
    if request.method == 'POST':
        form = TeacherCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Teacher added successfully!')
            return redirect('add_teacher')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = TeacherCreationForm()

    return render(request, 'teachers/add_teacher.html', {'form': form})

@user_passes_test(is_admin, login_url='login')
def search_teachers(request):
    query = request.GET.get('q', '')
    teachers = Teacher.objects.select_related('user').prefetch_related('subjects').all()

    if query:
        teachers = teachers.filter(
            Q(user__first_name__icontains=query) |
            Q(user__last_name__icontains=query) |
            Q(employee_id__icontains=query)
        )

    return render(request, 'teachers/search_teachers.html', {
        'teachers': teachers,
        'query': query,
    })