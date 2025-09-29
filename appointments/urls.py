from django.urls import path
from . import views

urlpatterns = [
    path('', views.AppointmentListView.as_view(), name='appointment_list'),
    path('create/', views.AppointmentCreateView.as_view(), name='appointment_create'),
    path('payment/<int:appointment_id>/', views.AppointmentPaymentView.as_view(), name='appointment_payment'),
    path('api/create-payment-intent/', views.create_payment_intent, name='create_payment_intent'),
    path('api/payment-success/', views.payment_success, name='payment_success'),
    path('success/<int:appointment_id>/', views.payment_success_page, name='payment_success_page'),
]