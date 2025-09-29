from django.contrib import admin
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['provider_name', 'appointment_time', 'client_email', 'is_paid', 'created_at']
    list_filter = ['is_paid', 'created_at', 'appointment_time']
    search_fields = ['provider_name', 'client_email']
    readonly_fields = ['created_at', 'stripe_payment_intent_id']
    ordering = ['-created_at']
