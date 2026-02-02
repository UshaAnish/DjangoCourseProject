from django.db import models
# Create your models here.

# Review model 
class DoctorReview(models.Model):
    patient_email = models.EmailField()
    review_text = models.TextField()

    def __str__(self):
        return self.patient_email
