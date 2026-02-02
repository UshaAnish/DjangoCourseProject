from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
from .forms import PatientUserForm, PatientProfileForm
from appoint_app.models import Appointment
from user_app.models import Patient_data
# Creating Patients Registration 
def patient_register(request):
    if request.method == 'POST':
        user_form = PatientUserForm(request.POST)
        profile_form = PatientProfileForm(request.POST)

        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()

            patient = profile_form.save(commit=False)
            patient.user = user
            patient.save()

            messages.success(request, "Registration successful! Please login.")
            return redirect('patient_login')
        else:
            messages.error(request, "Registration failed. Please correct the errors below.")
    else:
        user_form = PatientUserForm()
        profile_form = PatientProfileForm()

    return render(request, 'patient_register.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })

# Creating Patient Login
def patient_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, "Login successful. Welcome!")
            return redirect('patient_dashboard')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'patient_login.html')

# Viewing the Patient Details 

def patient_dashboard(request):
    patient = Patient_data.objects.filter(user=request.user).first()

    approved_appointments = []
    cancelled_appointments = []

    if patient:
        approved_appointments = Appointment.objects.filter(patient=patient,status='Approved')

        cancelled_appointments = Appointment.objects.filter(patient=patient,status='Cancelled')

    return render(request, 'patient_dashboard.html', {
        'patient': patient,
        'approved_appointments': approved_appointments,
        'cancelled_appointments': cancelled_appointments,
        'notification_count': approved_appointments.count() + cancelled_appointments.count()
    })
# Upadating the profile 
@login_required
def update_patient_profile(request):
    patient = Patient_data.objects.get(user=request.user)

    if request.method == 'POST':
        form = PatientProfileForm(
            request.POST,
            instance=patient
        )
        if form.is_valid():
            form.save()
            messages.success(
            request,"Patient profile updated successfully.",extra_tags='patient_update')
            return redirect('update_patient_profile')
    else:
        form = PatientProfileForm(instance=patient)

    return render( request,'patientupdate_profile.html',{'form': form})
# Logout function
def patient_logout(request):
    
    logout(request)
    return redirect('patient_login')