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
    path('login/', views.admin_login, name='admin_login'),
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('doctors/', views.doctor_list, name='doctor_list'),
    path('approve/<int:id>/', views.approve_doctor, name='approve_doctor'),
    path('patients/', views.patient_list, name='patient_list'),
    path('appointments/', views.appointment_list, name='appointment_list'),
    path('emergency/', views.emergency_list, name='emergency_list'),
    path('logout/', views.admin_logout, name='admin_logout'),
    path('delete-patient/<int:patient_id>/',views.delete_patient,name='delete_patient'),
    path('delete-doctor/<int:doctor_id>/',views.delete_doctor,name='delete_doctor'),
]