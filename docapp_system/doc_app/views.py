from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
from .forms import DoctorUserForm, DoctorProfileForm
from .models import Doctor
from appoint_app.models import Appointment
from django.contrib.auth.decorators import login_required
# Creating Doctor Registration
def doctor_register(request):
    if request.method == 'POST':
        user_form = DoctorUserForm(request.POST)
        profile_form = DoctorProfileForm(request.POST, request.FILES)

        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()

            doctor = profile_form.save(commit=False)
            doctor.user = user
            doctor.save()

            messages.success(request, "Registration successful. Wait for admin approval.")
            return redirect('doctor_login')
    else:
        user_form = DoctorUserForm()
        profile_form = DoctorProfileForm()

    return render(request, 'doctor_register.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })
# Creating Doctor Login
def doctor_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user:
            try:
                doctor = Doctor.objects.get(user=user)
            except Doctor.DoesNotExist:
                messages.error(request, "Doctor account not found.")
                return redirect('doctor_login')

            if not doctor.is_approved:
                messages.error(request, "Your account is not approved yet.")
                return redirect('doctor_login')

            login(request, user)
            messages.success(request, "Login successful.")
            return redirect('doctor_dashboard')
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'doctor_login.html')

# Viewing doctor details-Read
def doctor_dashboard(request):
    doctor = Doctor.objects.get(user=request.user)
    return render(request, 'doctor_dashboard.html', {'doctor': doctor})

def doctor_list_home(request):
    doctors = Doctor.objects.filter(is_approved=True)
    return render(request, 'doctor_list_home.html', {
        'doctors': doctors
    })

@login_required
def doctor_appointments(request):
    doctor = Doctor.objects.get(user=request.user)
    appointments = Appointment.objects.filter(doctor=doctor)

    return render(request, 'doctor_appointment.html', {
        'appointments': appointments
    })
# approving appointments
@login_required
def approve_appointment(request, id):
    appointment = Appointment.objects.get(id=id)
    appointment.status = 'Approved'
    appointment.save()

    messages.success(request, "Appointment approved successfully.")
    return redirect('doctor_appointments')

# rejecting appointments
def reject_appointment(request, id):
    appointment = Appointment.objects.get(id=id)
    appointment.status = 'Cancelled'
    appointment.save()

    # messages.success(request, "Appointment rejected successfully.")
    return redirect('doctor_appointments')

def doctor_logout(request):
    logout(request)
    return redirect('doctor_login')
# Viewing rescheduled appointmnets
@login_required
def doctorrescheduled_appointments(request):
    appointments = Appointment.objects.filter( doctor__user=request.user,status='Rescheduled').order_by('created_at')

    return render(request,'docrescheduled_appointments.html',{'appointments': appointments})
# approving rescheduled appointments
@login_required
def approve_reschedule(request, appointment_id):
    appointment = get_object_or_404(Appointment,id=appointment_id,doctor__user=request.user)
    appointment.status = 'Approved'
    appointment.save()

    messages.success(request, "Rescheduled appointment approved.")
    return redirect('doctor_appointment')
# rejecting rescheduled appointments
@login_required
def reject_reschedule(request, appointment_id):
    appointment = get_object_or_404(Appointment,id=appointment_id,doctor__user=request.user )
    appointment.status = 'Cancelled'
    appointment.save()

    messages.error(request, "Rescheduled appointment rejected.")
    return redirect('doctor_appointment')

# updating profile
@login_required
def update_doctor_profile(request):
    doctor = Doctor.objects.get(user=request.user)

    if request.method == 'POST':
        form = DoctorProfileForm(request.POST, request.FILES, instance=doctor)
        if form.is_valid():
            form.save()
            messages.success(request, "Doctor profile updated successfully.")
            return redirect('doctor_dashboard')
    else:
        form = DoctorProfileForm(instance=doctor)

    return render(request, 'update_profile.html', {'form': form})

