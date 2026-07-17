from django.db import models
from accounts.models import User
from courses.models import Subject

class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    employee_id = models.CharField(max_length=20, unique=True)
    subjects = models.ManyToManyField(Subject, related_name='teachers')
    department = models.CharField(max_length=100)

    def __str__(self):
        return self.user.get_full_name() or self.user.username