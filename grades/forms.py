from django import forms
from .models import Grade
from students.models import Student

class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ['student', 'subject', 'exam_type', 'marks_obtained', 'max_marks']

    def __init__(self, *args, teacher=None, **kwargs):
        super().__init__(*args, **kwargs)
        if teacher:
            self.fields['subject'].queryset = teacher.subjects.all()
            self.fields['student'].queryset = Student.objects.filter(
                course__subjects__in=teacher.subjects.all()
            ).distinct()