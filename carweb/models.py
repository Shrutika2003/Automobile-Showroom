from django.db import models

class TestDrive(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    mobile = models.CharField(max_length=15)
    car_model = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    message = models.TextField(blank=True)

    def __str__(self):
        return f"{self.name} - {self.car_model}"


from django.contrib import admin
from .models import TestDrive

admin.site.register(TestDrive)


