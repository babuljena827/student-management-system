from django import forms
from .models import Attendance
from students.models import Student

class AttendanceForm(forms.ModelForm):
    class Meta:
        model = Attendance
        fields = ['student', 'subject', 'date', 'status']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, teacher=None, **kwargs):
        super().__init__(*args, **kwargs)
        if teacher:
            # Only show subjects this teacher actually teaches
            self.fields['subject'].queryset = teacher.subjects.all()
            # Only show students enrolled in courses linked to those subjects
            self.fields['student'].queryset = Student.objects.filter(
                course__subjects__in=teacher.subjects.all()
            ).distinct()