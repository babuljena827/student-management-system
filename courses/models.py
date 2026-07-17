from django.db import models

class Course(models.Model):
    name = models.CharField(max_length=100)
    duration_years = models.PositiveIntegerField(default=3)

    def __str__(self):
        return self.name

class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='subjects')

    def __str__(self):
        return f"{self.code} - {self.name}"