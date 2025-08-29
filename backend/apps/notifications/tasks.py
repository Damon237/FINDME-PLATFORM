from celery import shared_task
from .sms_service import send_sms

@shared_task
def send_sms_task(to_number, message):
    return send_sms(to_number, message)
