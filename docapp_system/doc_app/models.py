from django.db import models
from django.contrib.auth.models import User
#Creating Doctor Model
class Doctor(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialization = models.CharField(max_length=100)
    email = models.CharField(max_length=50, unique=True)
    is_approved = models.BooleanField(default=False)
    image = models.ImageField(upload_to='doctors/', blank=True, null=True)
    def __str__(self):
        return self.user.first_name
