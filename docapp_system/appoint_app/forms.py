from django import forms
from .models import Appointment
from .models import EmergencyAppointment
# Forms fo Creating,Rescheduling,Emergency appointment
class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['email', 'doctor', 'specialization', 'date', 'time']
        widgets = {
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'doctor': forms.Select(attrs={'class': 'form-select'}),
            'specialization': forms.TextInput(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
        }
class RescheduleAppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['date', 'time']   
        widgets = {
            'date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
        }
class EmergencyAppointmentForm(forms.ModelForm):
    class Meta:
        model = EmergencyAppointment
        fields = [
            'patient_name',
            'patient_email',
            'booking_datetime',
            'description'
        ]
        widgets = {
            'patient_name': forms.TextInput(attrs={'class': 'form-control'}),
            'patient_email': forms.EmailInput(attrs={'class': 'form-control'}),
            'booking_datetime': forms.DateTimeInput(attrs={
                'class': 'form-control',
                'type': 'datetime-local'   # ✅ IMPORTANT
            }),
            'description': forms.Textarea(attrs={'class': 'form-control','rows': 4}),
        }

# class EmergencyAppointmentForm(forms.ModelForm):
#     class Meta:
#         model = EmergencyAppointment
#         fields = [
#             'patient_name',
#             'patient_email',
#             'doctor',
#             'description'
#         ]



        