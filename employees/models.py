from django.db import models

# Create your models here.
from django.db import models

# Create your models here.

class Employee(models.Model):
    employee_id=models.CharField(max_length=10)
    name=models.CharField(max_length=50)
    desination=models.CharField(max_length=50)
    
    def __str__(self):
        return f"{self.name} | {self.employee_id}"
