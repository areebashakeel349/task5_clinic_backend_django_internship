from django.db import models
from django.utils import timezone
# accounts/models.py (create an accounts app if not already)
from django.db import models

from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("The Email field must be set")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self.create_user(email, password, **extra_fields)


class CustomUser(AbstractUser):
    username = None  # remove username
    email = models.EmailField(unique=True)

    ROLE_CHOICES = (
        ("doctor", "Doctor"),
        ("patient", "Patient"),
        ("receptionist", "Receptionist"),
        ("admin", "Admin"),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []  # You can add first_name/last_name if needed

    objects = CustomUserManager()

    def __str__(self):
        return self.email

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()


# Doctor model
class Doctor(models.Model):
    user = models.OneToOneField('core.CustomUser', on_delete=models.CASCADE, limit_choices_to={'role': 'doctor'},null=True)
    name = models.CharField(max_length=100,unique=True, null=True, blank=True)
    specialty = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name} ({self.specialty})"


# Patient model
class Patient(models.Model):
    user = models.OneToOneField('core.CustomUser', on_delete=models.CASCADE, limit_choices_to={'role': 'patient'},null=True)
    name = models.CharField(max_length=100,unique=True, null=True, blank=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    age = models.PositiveIntegerField()

    def __str__(self):
        return self.name
    
class Receptionist(models.Model):
    user = models.OneToOneField('core.CustomUser', on_delete=models.CASCADE, limit_choices_to={'role': 'receptionist'})
    name = models.CharField(max_length=100,unique=True, null=True, blank=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.user.full_name


# Availability Slot model
class AvailabilitySlot(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='availability_slots')
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    is_booked = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.doctor.name} | {self.start_time} - {self.end_time}"



# ---------------------
# Appointment Model
# ---------------------
class Appointment(models.Model):
    STATUS_CHOICES = [
        ('booked', 'Booked'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('rescheduled', 'Rescheduled'),
        ('no_show', 'No Show'),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    slot = models.OneToOneField(AvailabilitySlot, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='booked')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.patient.name}  {self.slot.start_time} ({self.status})"

# ---------------------
# DoctorLeave Model
# ---------------------
class DoctorLeave(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    leave_date = models.DateField()
    reason = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.doctor.name} - Leave on {self.leave_date}"

# ---------------------
# CancellationLog Model
# ---------------------
class CancellationLog(models.Model):
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE)
    reason = models.TextField()
    cancelled_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cancelled: {self.appointment} on {self.cancelled_at}"

# ---------------------
# RescheduleLog Model (Optional but useful)
# ---------------------
class RescheduleLog(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE)
    old_slot = models.ForeignKey(AvailabilitySlot, related_name='old_slot', on_delete=models.SET_NULL, null=True)
    new_time = models.DateTimeField(default=timezone.now)
    reason = models.TextField(blank=True)
    rescheduled_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Rescheduled: {self.appointment.patient.name} on {self.rescheduled_at}"




class WeeklySchedule(models.Model):
    DAYS_OF_WEEK = [
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
        ('Saturday', 'Saturday'),
        ('Sunday', 'Sunday'),
    ]

    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    day_of_week = models.CharField(max_length=10, choices=DAYS_OF_WEEK)
    start_time = models.TimeField()
    end_time = models.TimeField()
    duration = models.IntegerField(help_text="Slot duration in minutes")

    def __str__(self):
        return f"{self.doctor.name} - {self.day_of_week} ({self.start_time} to {self.end_time})"
