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
    path('book/', views.book_appointment, name='book_appointment'),
    path('my-appointments/', views.my_appointments, name='my_appointments'),
    path('cancel/<int:id>/', views.cancel_appointment, name='cancel_appointment'),
    path('reschedule/<int:id>/', views.reschedule_appointment, name='reschedule_appointment'),
   path('emergency/', views.emergency_doctors, name='emergency_doctors'),
   path('emergency/book/<int:doctor_id>/', views.emergency_appointment, name='emergency_appointment'),
]
