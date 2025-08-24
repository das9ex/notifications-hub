import os

# Auth
API_KEY = os.getenv("API_KEY", "supersecret")

# Email (SMTP)
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT   = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER   = os.getenv("SMTP_USER", "yourgmail@gmail.com")
SMTP_PASS   = os.getenv("SMTP_PASS", "")

# Twilio (SMS) - optional
TWILIO_SID   = os.getenv("TWILIO_SID", "")
TWILIO_TOKEN = os.getenv("TWILIO_TOKEN", "")
TWILIO_FROM  = os.getenv("TWILIO_FROM", "")

# Slack - optional
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL", "")
