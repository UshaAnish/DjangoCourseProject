from django.shortcuts import render, redirect, get_object_or_404
# from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Appointment
from user_app.models import Patient_data
from doc_app.models import Doctor
from .forms import AppointmentForm,RescheduleAppointmentForm,EmergencyAppointmentForm

# Booking Appointments only after patient login
@login_required
def book_appointment(request):

    patient = Patient_data.objects.filter(user=request.user).first()

    if not patient:
        messages.error(request, "Patient profile not found.")
        return redirect('patient_register')

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = patient
            appointment.save()

            messages.success(request, "Appointment booked successfully.")
            return redirect('my_appointments')
    else:
        form = AppointmentForm(initial={'email': patient.email})

    return render(request, 'book_appointment.html', {'form': form})
# Viewing the appointments
@login_required
def my_appointments(request):

    patient = Patient_data.objects.filter(user=request.user).first()

    if not patient:
        messages.error(request, "Patient profile not found. Please register as a patient.")
        return redirect('patient_register')

    appointments = Appointment.objects.filter(patient=patient)

    return render(request, 'appointments.html', {
        'appointments': appointments
    })

@login_required
def appointments(request):
    patient = Patient_data.objects.get(user=request.user)
    appointments = Appointment.objects.filter(patient=patient)

    return render(request, 'appointments.html', {'appointments': appointments})

# Cancelling the appointments
@login_required
def cancel_appointment(request, id):
    appointment = get_object_or_404(Appointment, id=id, patient__user=request.user)
    appointment.status = 'Cancelled'
    appointment.save()
    messages.success(request, "Appointment cancelled successfully.")
    return redirect('my_appointments')

# Resheduling appointments-Dtae and Time
@login_required
def reschedule_appointment(request, id):
    appointment = get_object_or_404( Appointment,id=id,patient__user=request.user)

    if request.method == 'POST':

    #Block Changing the Selected Doctor
        if 'doctor' in request.POST:
            messages.error(
                request,
                "Doctor cannot be changed. Please cancel and book a new appointment."
            )
            return redirect('reschedule_appointment', id=id)

        form = RescheduleAppointmentForm(request.POST, instance=appointment)

        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.status = 'Rescheduled'
            appointment.save()

            messages.success(
                request,
                "Appointment date and time rescheduled successfully."
            )
            return redirect('my_appointments')

    else:
        form = RescheduleAppointmentForm(instance=appointment)

    return render(
        request,
        'reschedule_appointment.html',
        {
            'form': form,
            'appointment': appointment
        }
    )

# Booking Emergency appointments
def emergency_appointment(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    confirmation = None

    if request.method == 'POST':
        form = EmergencyAppointmentForm(request.POST)
        if form.is_valid():
            appoint = form.save(commit=False)
            appoint.doctor = doctor
            appoint.specialization = doctor.specialization
            appoint.save()

            confirmation = appoint  # ✅ THIS IS REQUIRED
            form = EmergencyAppointmentForm()
    else:
        form = EmergencyAppointmentForm()

    return render(request, 'emergency_booking.html', {
        'form': form,
        'doctor': doctor,
        'confirmation': confirmation
    })

# Viewing emergency doctors
def emergency_doctors(request):
    doctors = Doctor.objects.all()
    return render(request, 'emergency_doctors.html', {
        'doctors': doctors
    })
