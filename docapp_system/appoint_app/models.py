from django.db import models
from user_app.models import Patient_data
from doc_app.models import Doctor
# Creatin gAppointment and EmergencyAppointment Models
class Appointment(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Cancelled', 'Cancelled'),
        ('Rescheduled', 'Rescheduled'),
    ]

    patient = models.ForeignKey(Patient_data, on_delete=models.CASCADE)
    email = models.EmailField()
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    specialization = models.CharField(max_length=100)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.user.first_name} - {self.doctor.user.first_name}"
    
class EmergencyAppointment(models.Model):
     patient_name = models.CharField(max_length=100)
     patient_email = models.EmailField()
     doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
     specialization = models.CharField(max_length=100)
     description = models.TextField()
     booking_date = models.DateTimeField(auto_now_add=True)
     booking_datetime = models.DateTimeField() 

def __str__(self):
        return f"{self.patient_name} - {self.doctor.name}"