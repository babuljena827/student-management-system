from django.db import models
from students.models import Student

class Fee(models.Model):
    STATUS_CHOICES = (('paid', 'Paid'), ('pending', 'Pending'))

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='fees')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    due_date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')

    @property
    def balance(self):
        return self.total_amount - self.amount_paid

    def __str__(self):
        return f"{self.student} - {self.status}"