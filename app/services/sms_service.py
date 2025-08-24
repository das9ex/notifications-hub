from config import TWILIO_SID, TWILIO_TOKEN, TWILIO_FROM

try:
    from twilio.rest import Client
    twilio_available = True
except ImportError:
    twilio_available = False

def send_sms(to, message):
    if not twilio_available:
        print(f"[MOCK SMS] To: {to}, Message: {message}")
        return
    if not TWILIO_SID or not TWILIO_TOKEN:
        raise RuntimeError("Twilio not configured. Set TWILIO_SID and TWILIO_TOKEN.")
    client = Client(TWILIO_SID, TWILIO_TOKEN)
    client.messages.create(body=message, from_=TWILIO_FROM, to=to)
