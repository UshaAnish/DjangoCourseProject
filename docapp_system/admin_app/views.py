from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from doc_app.models import Doctor
from user_app.models import Patient_data
from appoint_app.models import Appointment,EmergencyAppointment
from django.contrib import messages
# CRUD OPERATIONS FOR ADMIN ROLE

# Creating login for admin
def admin_login(request):
    if request.method == 'POST':
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user and user.is_superuser:
            login(request, user)
            return redirect('admin_dashboard')
    return render(request, 'admin_login.html')

# Reading the total list of all doctors,patients,appointments,emergencyappointments
@login_required
def admin_dashboard(request):
    context = {
        'doctor_count': Doctor.objects.count(),
        'patient_count': Patient_data.objects.count(),
        'appointment_count': Appointment.objects.count(),
        'emergency_count': EmergencyAppointment.objects.count(),
    }
    return render(request, 'admin_dashboard.html', context)

# updating doctor status (approving doctor)
@login_required
def approve_doctor(request, id):
    doctor = Doctor.objects.get(id=id)
    doctor.is_approved = True
    doctor.save()
    return redirect('doctor_list')
# @login_required
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctor_list.html', {'doctors': doctors})

# @login_required
def patient_list(request):
    patients = Patient_data.objects.all()
    return render(request, 'patient_list.html', {'patients': patients})

# @login_required
def appointment_list(request):
    appointments = Appointment.objects.all()
    return render(request, 'appointment_list.html', {'appointments': appointments})

# @login_required
def emergency_list(request):
    emergencies = EmergencyAppointment.objects.all().order_by('-booking_date')
    return render(request, 'emergency_list.html', {'emergencies': emergencies})


def admin_logout(request):
    logout(request)
    return redirect('admin_login')

# Deleting patients
@login_required
def delete_patient(request, patient_id):
    patient = get_object_or_404(Patient_data, id=patient_id)

    patient.delete()
    messages.success(request, "Patient record deleted successfully.")

    return redirect('patient_list')
# Deleting Doctors
@login_required
def delete_doctor(request, doctor_id):
    if not request.user.is_superuser:
        messages.error(request, "You are not authorized to perform this action.")
        return redirect('doctor_list')

    doctor = get_object_or_404(Doctor, id=doctor_id)
    doctor.user.delete()

    messages.success(request, "Doctor record deleted successfully.",extra_tags="admin-msg")
    return redirect('doctor_list')





