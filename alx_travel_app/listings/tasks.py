from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_payment_confirmation(email, booking_reference):
    send_mail(
        "Payment Confirmation",
        f"Your booking {booking_reference} was successfully paid.",
        "noreply@travelapp.com",
        [email],
    )
