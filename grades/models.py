from django.db import models
from students.models import Student
from courses.models import Subject

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    marks_obtained = models.FloatField()
    max_marks = models.FloatField(default=100)
    exam_type = models.CharField(max_length=50, default='Final')
    date = models.DateField(auto_now_add=True)

    @property
    def percentage(self):
        return round((self.marks_obtained / self.max_marks) * 100, 2)

    def __str__(self):
        return f"{self.student} - {self.subject} - {self.marks_obtained}/{self.max_marks}"