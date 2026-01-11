import uuid
import requests
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Payment
from rest_framework import viewsets
from .models import Booking
from .serializers import BookingSerializer
from listings.tasks import send_booking_confirmation_email

@csrf_exempt
def initiate_payment(request):
    if request.method != "POST":
        return JsonResponse({"error": "Invalid request"}, status=400)

    booking_reference = str(uuid.uuid4())
    amount = request.POST.get("amount")
    email = request.POST.get("email")

    payment = Payment.objects.create(
        user=request.user,
        booking_reference=booking_reference,
        amount=amount,
        status="Pending",
    )

    chapa_url = "https://api.chapa.co/v1/transaction/initialize"
    headers = {
        "Authorization": f"Bearer {settings.CHAPA_SECRET_KEY}",
        "Content-Type": "application/json",
    }

    payload = {
        "amount": str(amount),
        "currency": "ETB",
        "email": email,
        "tx_ref": booking_reference,
        "callback_url": "http://localhost:8000/api/verify-payment/",
        "return_url": "http://localhost:8000/payment-success/",
        "customization": {
            "title": "Travel Booking Payment",
            "description": "Booking payment via Chapa",
        },
    }

    response = requests.post(chapa_url, json=payload, headers=headers)
    data = response.json()

    if response.status_code == 200:
        payment.transaction_id = data["data"]["tx_ref"]
        payment.save()

        return JsonResponse({
            "payment_url": data["data"]["checkout_url"]
        })

    payment.status = "Failed"
    payment.save()
    return JsonResponse({"error": "Payment initiation failed"}, status=400)


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

    def perform_create(self, serializer):
        booking = serializer.save()

        # Trigger Celery email task
        send_booking_confirmation_email.delay(
            booking.user.email,
            booking.listing.title
        )