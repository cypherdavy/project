from django.db import models

# Create your models here.
class Fir(models.Model):
    name=models.CharField( max_length=50)
    dob=models.CharField( max_length=50)    
    fno=models.CharField( max_length=50)
    dof=models.CharField( max_length=50)
    addr=models.CharField( max_length=50)
    cno=models.CharField( max_length=50)
    details=models.CharField( max_length=500)
    act=models.CharField( max_length=50)
    img=models.FileField(upload_to='images/')
    gender=models.CharField( max_length=50)
class Upload(models.Model):
    img=models.FileField(upload_to='upload/')
class Account(models.Model):
    uname=models.CharField( max_length=50)
    pass1=models.CharField( max_length=50) 
class Police(models.Model):
    sname=models.CharField( max_length=50)
    email=models.CharField( max_length=50)    
    cno=models.CharField( max_length=50)
    uname=models.CharField( max_length=50)
    pass1=models.CharField( max_length=50)
   