from django import forms
from .models import DoctorReview

class DoctorReviewForm(forms.ModelForm):
    class Meta:
        model = DoctorReview
        fields = ['patient_email', 'review_text']
        widgets = {
            'patient_email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email'
            }),
            'review_text': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Review about the doctor:',
                'rows': 5
            }),
        }
