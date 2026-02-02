"""
URL configuration for docapp_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.doctor_register, name='doctor_register'),
    path('login/', views.doctor_login, name='doctor_login'),
    path('dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    path('doc-list/', views.doctor_list_home, name='doctor_list_home'),
    path('appointments/', views.doctor_appointments, name='doctor_appointments'),
    path('approve/<int:id>/', views.approve_appointment, name='approve_appointment'),
    path('reject/<int:id>/', views.reject_appointment, name='reject_appointment'),
    path('appointments/rescheduled/',views.doctorrescheduled_appointments,name='doctorrescheduled_appointments'),
    path('appointments/approve/<int:appointment_id>/',views.approve_reschedule,name='approve_reschedule'),
    path('appointments/reject/<int:appointment_id>/',views.reject_reschedule,name='reject_reschedule'),
    path('logout/', views.doctor_logout, name='doctor_logout'),
    path('doctor/profile/update/', views.update_doctor_profile, name='update_doctor_profile'),
]
