from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_rsvp_confirmation(email, event_name):
    subject = f"RSVP Confirmation for {event_name}"
    message = f"Thank you for RSVPing to {event_name}! See you there!"
    from_email = settings.DEFAULT_FROM_EMAIL
    recipient_list = [email]

    send_mail(subject, message, from_email, recipient_list)
    return f"Email sent to {email}"
