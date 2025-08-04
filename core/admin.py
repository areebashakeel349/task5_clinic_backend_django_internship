from django.contrib import admin
from .models import Doctor, Patient, AvailabilitySlot,Appointment,RescheduleLog,CancellationLog,DoctorLeave,WeeklySchedule,CustomUser
from django.contrib.auth.admin import UserAdmin


class CustomUserAdmin(UserAdmin):
    model = CustomUser
    
    list_display = ['email', 'first_name', 'last_name', 'role', 'is_staff']
    list_filter = ['role', 'is_staff', 'is_superuser']
    ordering = ['email']
    search_fields = ['email', 'first_name', 'last_name']
    
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'role')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2', 'role', 'first_name', 'last_name')}
        ),
    )

admin.site.register(CustomUser, CustomUserAdmin)



admin.site.register(Doctor)
admin.site.register(Patient)
admin.site.register(AvailabilitySlot)
admin.site.register(Appointment)
admin.site.register(RescheduleLog)
admin.site.register(CancellationLog)
admin.site.register(DoctorLeave)
admin.site.register(WeeklySchedule)

