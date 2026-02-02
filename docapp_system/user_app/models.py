from django.db import models
from django.contrib.auth.models import User

class Patient_data(models.Model): 
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    email = models.CharField(max_length=50, unique=True)
    age = models.IntegerField()
    address = models.TextField()
    phone = models.CharField(max_length=15)

    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
    ]
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)

    def __str__(self): 
        return self.user.first_name