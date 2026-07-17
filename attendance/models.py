from django.db import models
from students.models import Student
from courses.models import Subject
from teachers.models import Teacher

class Attendance(models.Model):
    STATUS_CHOICES = (('present', 'Present'), ('absent', 'Absent'))

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendances')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    marked_by = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    class Meta:
        unique_together = ('student', 'subject', 'date')

    def __str__(self):
        return f"{self.student} - {self.subject} - {self.date} - {self.status}"