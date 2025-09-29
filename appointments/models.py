from django.db import models
from django.utils import timezone

class Appointment(models.Model):
    provider_name = models.CharField(max_length=200)
    appointment_time = models.DateTimeField()
    client_email = models.EmailField()
    created_at = models.DateTimeField(default=timezone.now)
    stripe_payment_intent_id = models.CharField(max_length=100, blank=True, null=True)
    is_paid = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Appointment with {self.provider_name} on {self.appointment_time} for {self.client_email}"
    
    class Meta:
        ordering = ['appointment_time']
