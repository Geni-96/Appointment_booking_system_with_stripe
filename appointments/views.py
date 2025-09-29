from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from django.utils.decorators import method_decorator
from django.views import View
import stripe
import json
from .models import Appointment
from .forms import AppointmentForm

# Configure Stripe
stripe.api_key = settings.STRIPE_SECRET_KEY

class AppointmentListView(View):
    def get(self, request):
        appointments = Appointment.objects.all()
        return render(request, 'appointments/list.html', {'appointments': appointments})

class AppointmentCreateView(View):
    def get(self, request):
        form = AppointmentForm()
        return render(request, 'appointments/create.html', {
            'form': form,
            'stripe_publishable_key': settings.STRIPE_PUBLISHABLE_KEY
        })
    
    def post(self, request):
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save()
            # Redirect to payment page
            return redirect('appointment_payment', appointment_id=appointment.id)
        return render(request, 'appointments/create.html', {
            'form': form,
            'stripe_publishable_key': settings.STRIPE_PUBLISHABLE_KEY
        })

class AppointmentPaymentView(View):
    def get(self, request, appointment_id):
        try:
            appointment = Appointment.objects.get(id=appointment_id)
            return render(request, 'appointments/payment.html', {
                'appointment': appointment,
                'stripe_publishable_key': settings.STRIPE_PUBLISHABLE_KEY
            })
        except Appointment.DoesNotExist:
            return redirect('appointment_list')

@csrf_exempt
@require_POST
def create_payment_intent(request):
    try:
        data = json.loads(request.body)
        appointment_id = data.get('appointment_id')
        
        appointment = Appointment.objects.get(id=appointment_id)
        
        # Create a PaymentIntent with Stripe
        intent = stripe.PaymentIntent.create(
            amount=5000,  # $50.00 in cents
            currency='usd',
            metadata={
                'appointment_id': appointment.id,
                'provider_name': appointment.provider_name,
                'client_email': appointment.client_email,
            }
        )
        
        # Save the PaymentIntent ID to the appointment
        appointment.stripe_payment_intent_id = intent.id
        appointment.save()
        
        return JsonResponse({
            'client_secret': intent.client_secret
        })
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
@require_POST
def payment_success(request):
    try:
        data = json.loads(request.body)
        payment_intent_id = data.get('payment_intent_id')
        
        # Find the appointment and mark it as paid
        appointment = Appointment.objects.get(stripe_payment_intent_id=payment_intent_id)
        appointment.is_paid = True
        appointment.save()
        
        return JsonResponse({'success': True})
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

def payment_success_page(request, appointment_id):
    try:
        appointment = Appointment.objects.get(id=appointment_id, is_paid=True)
        return render(request, 'appointments/success.html', {'appointment': appointment})
    except Appointment.DoesNotExist:
        return redirect('appointment_list')
