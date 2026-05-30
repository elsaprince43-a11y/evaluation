from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    age = models.IntegerField(max_length=5)
    course = models.CharField(max_length=50)
    joined_date = models.DateTimeField(auto_now_add=True)