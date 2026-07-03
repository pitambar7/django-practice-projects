from django.db import models

# Create your models here.
class course(models.Model):
    title=models.CharField(max_length=50)
    desc=models.TextField()
    price=models.IntegerField()
    image=models.ImageField(upload_to='image')#pip install pillow
class student(models.Model):
    name=models.CharField(max_length=50)
    age=models.IntegerField()
    address=models.CharField(max_length=100)
    email=models.EmailField()    

