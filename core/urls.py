from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from . import views
from .views import register_user

urlpatterns = [

    path('signup/', register_user), 
    path('login/', obtain_auth_token),
    # Doctor
    path('api/doctors/', views.doctor_list_create),
    path('api/doctors/<int:pk>/', views.doctor_detail),

    # Patient
    path('api/patients/', views.patient_list_create),
    path('api/patients/<int:pk>/', views.patient_detail),

    # AvailabilitySlot
    path('api/availability-slots/', views.availability_list_create),
    path('api/availability-slots/<int:pk>/', views.availability_detail),

    # Appointment
    path('api/appointments/', views.appointment_list_create),
    path('api/appointments/<int:pk>/', views.appointment_detail),

    # DoctorLeave
    path('api/doctor-leaves/', views.doctorleave_list_create),
    path('api/doctor-leaves/<int:pk>/', views.doctorleave_detail),

    # RescheduleLog
    path('api/reschedule-logs/', views.reschedulelog_list_create),
    path('api/reschedule-logs/<int:pk>/', views.reschedulelog_detail),

    # CancellationLog
    path('api/cancellation-logs/', views.cancellog_list_create),
    path('api/cancellation-logs/<int:pk>/', views.cancellog_detail),
]
