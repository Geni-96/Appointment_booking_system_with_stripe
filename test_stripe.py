#!/usr/bin/env python
"""
Quick test script to verify Stripe API keys work
Run this with: python test_stripe.py
"""
import os
import sys
import django
from dotenv import load_dotenv
from pathlib import Path

# Load environment variables from .env file
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / '.env')

# Add the project root to the path
sys.path.append('/Users/gnaneswarilolugu/Library/CloudStorage/OneDrive-IndianaUniversity/sofia_assessment')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'appointment_project.settings')
django.setup()

import stripe
from django.conf import settings

def test_stripe_keys():
    print("Testing Stripe API keys...")
    
    # Configure Stripe
    stripe.api_key = settings.STRIPE_SECRET_KEY
    
    try:
        # Try to create a simple PaymentIntent
        intent = stripe.PaymentIntent.create(
            amount=5000,  # $50.00
            currency='usd',
            metadata={'test': 'true'}
        )
        
        print("✅ SUCCESS: Stripe keys are working!")
        print(f"Created PaymentIntent: {intent.id}")
        print(f"Status: {intent.status}")
        print(f"Amount: ${intent.amount/100:.2f}")
        return True
        
    except stripe.error.AuthenticationError as e:
        print("❌ ERROR: Invalid Stripe API key")
        print(f"Details: {e}")
        return False
        
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False

if __name__ == "__main__":
    print("Stripe Configuration Test")
    print("=" * 40)
    print(f"Publishable Key: {settings.STRIPE_PUBLISHABLE_KEY[:20]}...")
    print(f"Secret Key: {settings.STRIPE_SECRET_KEY[:20]}...")
    print("=" * 40)
    test_stripe_keys()