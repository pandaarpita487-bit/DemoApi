from django.db import models

# Create your models here.
class signupModel(models.Model):
    User_Name=models.CharField(max_length=40)
    Email=models.EmailField(primary_key=True)
    Password=models.CharField(max_length=30)

    def __str__(self):
        return self.Email