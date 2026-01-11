from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_payment_confirmation(email, booking_reference):
    send_mail(
        "Payment Confirmation",
        f"Your booking {booking_reference} was successfully paid.",
        "noreply@travelapp.com",
        [email],
    )


@shared_task
def send_booking_confirmation_email(user_email, listing_title):
    subject = "Booking Confirmation"
    message = f"Your booking for '{listing_title}' has been confirmed."
    
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [user_email],
        fail_silently=False,
    )