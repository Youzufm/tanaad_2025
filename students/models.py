from django.db import models

# Create your models here.
class register(models.Model):
    name=models.CharField(max_length=255)
    phone=models.IntegerField()
    gender=models.CharField(max_length=5)
    address=models.CharField()