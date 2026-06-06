from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=150)
    employee_id = models.CharField(max_length=50, unique=True)
    grade = models.CharField(max_length=50)
    leave_taken = models.FloatField(default=0)

    def __str__(self):
        return f'{self.name} ({self.employee_id})'
