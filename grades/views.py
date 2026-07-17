from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Grade
from .forms import GradeForm
from students.models import Student
from teachers.models import Teacher 


def is_teacher(user):
    return user.is_authenticated and user.role == 'teacher'


def is_student(user):
    return user.is_authenticated and user.role == 'student'


@user_passes_test(is_teacher, login_url='login')
def add_grade(request):
    teacher = Teacher.objects.get(user=request.user)

    if request.method == 'POST':
        form = GradeForm(request.POST, teacher=teacher)
        if form.is_valid():
            form.save()
            messages.success(request, 'Grade added successfully!')
            return redirect('add_grade')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = GradeForm(teacher=teacher)

    return render(request, 'grades/add_grade.html', {'form': form})

@user_passes_test(is_student, login_url='login')
def view_grades(request):
    student = Student.objects.get(user=request.user)
    grades = Grade.objects.filter(student=student).order_by('-date')

    return render(request, 'grades/view_grades.html', {'grades': grades})

from django.http import HttpResponse
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch
from django.conf import settings


@user_passes_test(is_student, login_url='login')
def download_report_card(request):
    student = Student.objects.get(user=request.user)
    grades = Grade.objects.filter(student=student).order_by('subject__code')

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="report_card_{student.roll_number}.pdf"'

    doc = SimpleDocTemplate(response, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    navy = colors.HexColor('#16223D')
    gold = colors.HexColor('#C9962C')

    title_style = styles['Title']
    title_style.textColor = navy
    story.append(Paragraph(settings.COLLEGE_NAME, title_style))
    story.append(Paragraph("Official Report Card", styles['Heading2']))
    story.append(Spacer(1, 12))

    info = f"""
    <b>Name:</b> {student.user.get_full_name()}<br/>
    <b>Roll Number:</b> {student.roll_number}<br/>
    <b>Course:</b> {student.course}<br/>
    <b>Year:</b> {student.year}
    """
    story.append(Paragraph(info, styles['Normal']))
    story.append(Spacer(1, 20))

    data = [['Subject', 'Exam Type', 'Marks Obtained', 'Max Marks', 'Percentage']]
    for g in grades:
        data.append([
            str(g.subject),
            g.exam_type,
            str(g.marks_obtained),
            str(g.max_marks),
            f"{g.percentage}%"
        ])

    table = Table(data, colWidths=[1.6*inch, 1.2*inch, 1.2*inch, 1*inch, 1*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), navy),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F7F5F0')]),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 8),
        ('TOPPADDING', (0, 0), (-1, 0), 8),
    ]))
    story.append(table)

    doc.build(story)
    return response