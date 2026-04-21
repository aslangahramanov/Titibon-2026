import threading
from django.core.mail import EmailMultiAlternatives
from django.conf import settings

def send_order_confirmation_email(subject, body, html_message, to_emails):
    def send_email():
        email = EmailMultiAlternatives(
            subject=subject,
            body=body,  
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=to_emails
        )
        email.attach_alternative(html_message, "text/html")
        email.send()

    threading.Thread(target=send_email).start()
