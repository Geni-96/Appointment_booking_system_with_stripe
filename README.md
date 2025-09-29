# Django Appointment Booking System with Stripe Integration

A simple Django web application for booking appointments with integrated Stripe payment processing.

<img width="1999" height="923" alt="image1" src="https://github.com/user-attachments/assets/3f3c8507-5728-44f2-a4c7-5ab1d061a67e" />
<img width="1999" height="1014" alt="image3" src="https://github.com/user-attachments/assets/041d6658-5e81-4151-9f1f-5fec449ac1c2" />
<img width="1999" height="596" alt="image4" src="https://github.com/user-attachments/assets/ca6e7eca-2487-4add-92ea-736ebbc9abb1" />
<img width="1999" height="804" alt="image5" src="https://github.com/user-attachments/assets/e480137c-b7d3-43f0-8a7f-d23c6060557f" />

## Features

- **Appointment Model**: Create appointments with provider name, appointment time, and client email
- **Web Forms**: User-friendly forms for creating appointments
- **Stripe Integration**: Secure payment processing using Stripe's test keys
- **Payment Flow**: Complete checkout process with PaymentIntent
- **Admin Interface**: Django admin panel for managing appointments
- **Responsive Design**: Bootstrap-styled templates for mobile and desktop

## Requirements

- Python 3.8+
- Django 5.2+
- Stripe Python library

## Setup Instructions

### 1. Clone and Navigate to Project
```bash
cd /path/to/your/project/sofia_assessment
```

### 2. Activate Virtual Environment
```bash
source .venv/bin/activate
```

### 3. Install Dependencies
Dependencies should already be installed, but if needed:
```bash
pip install django stripe
```

### 4. Configure Stripe Keys

**Option A: Using Environment Variables (Recommended)**
1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```
2. Edit `.env` and add your actual Stripe test keys:
   ```bash
   STRIPE_PUBLISHABLE_KEY=pk_test_your_actual_publishable_key_here
   STRIPE_SECRET_KEY=sk_test_your_actual_secret_key_here
   ```

**Option B: Direct in Settings**
Edit `appointment_project/settings.py` and replace the keys directly.

Get your test keys from: https://dashboard.stripe.com/test/apikeys

### 6. Run Migrations
```bash
python manage.py migrate
```

### 7. Create Superuser (Optional)
To access the Django admin panel:
```bash
python manage.py createsuperuser
```

### 8. Test Stripe Integration

Before running the full application, you can test if your Stripe keys work:
```bash
python test_stripe.py
```
You should see: "✅ SUCCESS: Stripe keys are working!"

### 9. Run Development Server
```bash
python manage.py runserver
```

The application will be available at: http://127.0.0.1:8000/

## Usage

### Booking an Appointment

1. **View Appointments**: Visit the home page to see all appointments
2. **Create New Appointment**: Click "Book New Appointment"
3. **Fill Form**: Enter provider name, appointment time, and email
4. **Payment**: Complete payment using Stripe's test card numbers
5. **Confirmation**: View success page and appointment details

### Test Payment Information

This application uses Stripe's test keys. Use these test card numbers:

- **Successful Payment**: 4242424242424242
- **Declined Payment**: 4000000000000002
- **Insufficient Funds**: 4000000000009995

- **Expiry**: Any future date (e.g., 12/25)
- **CVC**: Any 3 digits (e.g., 123)
- **ZIP**: Any 5 digits (e.g., 12345)

### Admin Panel

Access the admin panel at http://127.0.0.1:8000/admin/ to:
- View all appointments
- Filter by payment status
- Search by provider name or client email
- Manage appointment records

## Stripe Integration Details

### Test Keys Configuration
- **Publishable Key**: Set via `STRIPE_PUBLISHABLE_KEY` environment variable
- **Secret Key**: Set via `STRIPE_SECRET_KEY` environment variable

**Note**: The actual test keys are stored in the `.env` file and should never be committed to version control.

### How It Works

1. **PaymentIntent Creation**: When user proceeds to payment, a PaymentIntent is created on Stripe
2. **Client-Side Confirmation**: Stripe.js securely collects payment details and confirms payment
3. **Webhook Alternative**: Instead of webhooks, the application uses client-side success confirmation
4. **Database Update**: Payment success updates the appointment's `is_paid` status

### Payment Flow

1. User creates appointment → Stored in database
2. User redirected to payment page → PaymentIntent created
3. User enters payment details → Stripe processes payment
4. Payment successful → Database updated, success page shown

## Project Structure

```
appointment_project/
├── manage.py
├── appointment_project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── appointments/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── forms.py
    ├── models.py
    ├── urls.py
    ├── views.py
    ├── migrations/
    └── templates/
        └── appointments/
            ├── base.html
            ├── list.html
            ├── create.html
            ├── payment.html
            └── success.html
```

## API Endpoints

- `GET /` - List all appointments
- `GET /create/` - Show appointment creation form
- `POST /create/` - Process appointment creation
- `GET /payment/<id>/` - Show payment page for appointment
- `POST /api/create-payment-intent/` - Create Stripe PaymentIntent
- `POST /api/payment-success/` - Handle payment success
- `GET /success/<id>/` - Show payment success page

## Models

### Appointment
- `provider_name`: CharField - Name of the healthcare provider
- `appointment_time`: DateTimeField - Scheduled appointment time
- `client_email`: EmailField - Client's email address
- `created_at`: DateTimeField - When appointment was created
- `stripe_payment_intent_id`: CharField - Stripe PaymentIntent ID
- `is_paid`: BooleanField - Payment status

## Security Notes

- Uses Django's CSRF protection
- Stripe handles sensitive payment data
- No payment information stored locally
- Test keys only - safe for development

## Troubleshooting

### Common Issues

1. **Module Not Found**: Ensure virtual environment is activated
2. **Migration Errors**: Run `python manage.py makemigrations` first
3. **Stripe Errors**: Check network connection and test keys
4. **Template Errors**: Ensure templates directory exists

### Development Tips

- Use browser dev tools to debug JavaScript payment integration
- Check Django logs for server-side errors
- Use Stripe Dashboard to view test payments
- Test with different card numbers to simulate various scenarios

## Next Steps for Production

1. Replace test Stripe keys with live keys
2. Set up proper webhook endpoints for payment confirmation
3. Add email notifications for appointment confirmations
4. Implement user authentication and authorization
5. Add appointment cancellation and rescheduling
6. Set up proper logging and monitoring
7. Configure static file serving
8. Add form validation and error handling improvements

---

This is a demonstration project showcasing Django web development with Stripe payment integration. All payments are processed using Stripe's test environment and no real charges are made.
