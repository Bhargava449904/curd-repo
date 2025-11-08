from django.db import models

# Create your models here.
class student(models.Model):
    id=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=50)
    email=models.EmailField()
    mob=models.CharField(max_length=10 ,unique=True)
    profile=models.URLField()
