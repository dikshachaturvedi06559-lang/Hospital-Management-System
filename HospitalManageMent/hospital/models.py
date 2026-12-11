from django.db import models

# Create your models here.
class Appointment(models.Model):
    name=models.CharField(max_length=100)
    age =models.PositiveIntegerField()
    phone =models.CharField(max_length=15)
    date =models.DateField()
    department =models.CharField(max_length=100)

def __str__(self):
   return self.name

