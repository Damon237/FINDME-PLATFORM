from twilio.rest import Client
from decouple import config

# Load credentials from .env
account_sid = config('TWILIO_ACCOUNT_SID')
auth_token = config('TWILIO_AUTH_TOKEN')
twilio_number = config('TWILIO_PHONE_NUMBER')

client = Client(account_sid, auth_token)

def send_sms(to_number, message):
    """
    Send an SMS to the given phone number
    """
    try:
        message = client.messages.create(
            body=message,
            from_=twilio_number,
            to=to_number
        )
        return message.sid
    except Exception as e:
        print(f"Error sending SMS: {e}")
        return None
